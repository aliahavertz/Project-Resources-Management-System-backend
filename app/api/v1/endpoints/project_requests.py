
import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models.project_request import ProjectRequest
from app.schemas.project_request import (
    ProjectRequestCreate,
    ProjectRequestResponse,
    ProjectRequestUpdate,
)


router = APIRouter(
    prefix="/project-requests",
    tags=["Project Requests"],
)


@router.post(
    "/",
    response_model=ProjectRequestResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_project_request(
    request: ProjectRequestCreate,
    db: Session = Depends(get_db),
):
    reference_number = f"REQ-{uuid.uuid4().hex[:8].upper()}"

    project_request = ProjectRequest(
        reference_number=reference_number,
        **request.model_dump(),
    )

    db.add(project_request)
    db.commit()
    db.refresh(project_request)

    return project_request


@router.get(
    "/",
    response_model=list[ProjectRequestResponse],
)
def get_project_requests(db: Session = Depends(get_db)):
    return db.query(ProjectRequest).order_by(
        ProjectRequest.created_at.desc()
    ).all()


@router.get(
    "/{request_id}",
    response_model=ProjectRequestResponse,
)
def get_project_request(
    request_id: uuid.UUID,
    db: Session = Depends(get_db),
):
    project_request = db.get(ProjectRequest, request_id)

    if not project_request:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project request not found",
        )

    return project_request


@router.patch(
    "/{request_id}",
    response_model=ProjectRequestResponse,
)
def update_project_request(
    request_id: uuid.UUID,
    request: ProjectRequestUpdate,
    db: Session = Depends(get_db),
):
    project_request = db.get(ProjectRequest, request_id)

    if not project_request:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project request not found",
        )

    updates = request.model_dump(exclude_unset=True)

    if not updates or any(value is None for value in updates.values()):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="A valid status update is required",
        )

    for field, value in updates.items():
        setattr(project_request, field, value)

    db.commit()
    db.refresh(project_request)

    return project_request
