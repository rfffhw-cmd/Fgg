from __future__ import annotations

import os
from contextlib import asynccontextmanager
from typing import Any

from fastapi import Depends, FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session

from .crud import attach_file, create_project, ensure_seed_data, get_admin_metrics, get_project, list_projects
from .database import Base, SessionLocal, engine, get_db
from .migrations import run_schema_migrations
from .pipeline import queue_project_processing
from .provider_status import get_provider_status
from .schemas import AdminMetrics, ProjectCreate, ProjectDetail, ProjectSummary, ProjectUploadResponse
from .storage import STORAGE_DIR, ensure_storage_dir, save_upload_file


@asynccontextmanager
async def lifespan(_: FastAPI):
    Base.metadata.create_all(bind=engine)
    run_schema_migrations(engine)
    ensure_storage_dir()
    db = SessionLocal()
    try:
        ensure_seed_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="DubAI API",
    version="1.1.0",
    description="Backend API for an AI video dubbing platform",
    lifespan=lifespan,
)

raw_origins = os.getenv("BACKEND_CORS_ORIGINS", "http://localhost:3000")
allowed_origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]
allow_all_origins = raw_origins.strip() == "*"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] if allow_all_origins else allowed_origins,
    allow_credentials=False if allow_all_origins else True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory=STORAGE_DIR, check_dir=False), name="uploads")


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "message": "DubAI API is running",
        "supported_languages": ["ar", "en", "es"],
        "health": "/health",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/languages")
def languages() -> list[dict[str, str]]:
    return [
        {"code": "ar", "label": "العربية"},
        {"code": "en", "label": "English"},
        {"code": "es", "label": "Español"},
    ]


@app.get("/provider-status")
def provider_status() -> dict[str, Any]:
    return get_provider_status()


@app.get("/projects", response_model=list[ProjectSummary])
def projects(db: Session = Depends(get_db)) -> list[dict[str, Any]]:
    return list_projects(db)


@app.post("/projects", response_model=ProjectSummary, status_code=201)
def create_new_project(payload: ProjectCreate, db: Session = Depends(get_db)) -> dict[str, Any]:
    return create_project(db, payload)


@app.get("/projects/{project_id}", response_model=ProjectDetail)
def project_detail(project_id: str, db: Session = Depends(get_db)) -> dict[str, Any]:
    project = get_project(db, project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@app.post("/projects/{project_id}/file", response_model=ProjectUploadResponse)
async def upload_project_file(
    project_id: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> dict[str, str]:
    try:
        saved_name, saved_path = await save_upload_file(project_id, file)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    project = attach_file(db, project_id, saved_name, saved_path)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    queue_project_processing(project_id)

    return {
        "project_id": project_id,
        "file_name": saved_name,
        "file_url": f"/uploads/{project_id}/{saved_name}",
        "message": "File uploaded and processing pipeline started successfully.",
    }


@app.post("/projects/{project_id}/process")
def start_project_processing(project_id: str) -> dict[str, str]:
    queued = queue_project_processing(project_id)
    return {
        "project_id": project_id,
        "status": "queued" if queued else "already_running",
    }


@app.get("/admin/metrics", response_model=AdminMetrics)
def admin_metrics(db: Session = Depends(get_db)) -> dict[str, int]:
    return get_admin_metrics(db)
