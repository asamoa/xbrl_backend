import subprocess
from pathlib import Path

def process_job(job_id: str, file_path: Path, jobs: dict):
    """
    Process an XBRL/iXBRL file using Arelle CLI to generate HTML report.
    """
    jobs[job_id]["status"] = "PROCESSING"

    try:
        output_html_path = file_path.with_suffix(".html")

        # Call Arelle CLI (replace path if needed)
        subprocess.run([
            "python", "arelle/arelleCmdLine.py",
            "--file", str(file_path),
            "--html", str(output_html_path)
        ], check=True)

        if not output_html_path.exists():
            raise Exception("HTML generation failed")

        jobs[job_id]["status"] = "COMPLETED"
        jobs[job_id]["result"] = {"html_file": str(output_html_path)}

    except subprocess.CalledProcessError as e:
        jobs[job_id]["status"] = "FAILED"
        jobs[job_id]["error"] = f"Arelle CLI error: {e}"
    except Exception as e:
        jobs[job_id]["status"] = "FAILED"
        jobs[job_id]["error"] = str(e)
