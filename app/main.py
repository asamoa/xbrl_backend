from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from app.api.routes import router
from pathlib import Path

app = FastAPI(title="XBRL Ingestion API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for testing, restrict in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router)

# Templates setup
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

# Root route
@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
