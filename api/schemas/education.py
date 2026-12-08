from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class EducationBase(BaseModel):
    school_name: str = Field(..., min_length=1)
    major: str | None = None
    admission_date: date
    graduation_date: date | None = None
    gpa: float | None = Field(None, ge=0, le=4.5)
    status: str


class EducationCreate(EducationBase):
    pass


class EducationCreateResponse(EducationCreate):
    education_id: int
    model_config = ConfigDict(from_attributes=True)


class Education(EducationCreateResponse):
    pass