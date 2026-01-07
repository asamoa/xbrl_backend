from fastapi import APIRouter, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse
from uuid import uuid4
from pathlib import Path
from app.services.processor import process_job

router = APIRouter()
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
jobs = {}

# Upload endpoint
@router.post("/upload")
async def upload_file(file: UploadFile = File(...), background_tasks: BackgroundTasks = None):
    job_id = str(uuid4())
    file_path = UPLOAD_DIR / f"{job_id}_{file.filename}"

    contents = await file.read()
    if not contents:
        raise HTTPException(400, "Empty file")
    file_path.write_bytes(contents)

    jobs[job_id] = {
        "id": job_id,
        "status": "PENDING",
        "filename": file.filename,
        "error": None,
        "result": None,
    }

    # Launch background job
    background_tasks.add_task(process_job, job_id, file_path, jobs)
    return {"job_id": job_id}

# Job status endpoint
@router.get("/jobs/{job_id}")
def get_job_status(job_id: str):
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    return job

# Serve HTML report when completed
@router.get("/jobs/{job_id}/html")
def get_job_html(job_id: str):
    job = jobs.get(job_id)
    if not job:
        raise HTTPException(404, "Job not found")
    if job["status"] != "COMPLETED":
        raise HTTPException(400, "Job not completed yet")

    html_file = job["result"]["html_file"]
    return FileResponse(html_file, media_type="text/html", filename=Path(html_file).name)
