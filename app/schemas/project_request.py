
import uuid
from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProjectRequestBase(BaseModel):
    project_name: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1)
    requesting_department: str = Field(min_length=1, max_length=100)
    project_manager: str = Field(min_length=1, max_length=150)
    start_date: date
    end_date: date
    estimated_budget: Decimal = Field(gt=0)
    required_resources: str = Field(min_length=1)
    objectives: str = Field(min_length=1)
    expected_outcomes: str = Field(min_length=1)
    additional_remarks: str | None = None


class ProjectRequestCreate(ProjectRequestBase):
    pass


class ProjectRequestUpdate(BaseModel):
    status: str | None = Field(default=None, max_length=50)


class ProjectRequestResponse(ProjectRequestBase):
    id: uuid.UUID
    reference_number: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
