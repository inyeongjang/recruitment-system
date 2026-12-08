from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class ExperienceBase(BaseModel):
    type: str
    title: str = Field(..., min_length=1)
    organization: str | None = None
    start_date: date
    end_date: date | None = None
    role: str | None = None
    description: str | None = None
    achievement: str | None = None


class ExperienceCreate(ExperienceBase):
    pass


class ExperienceCreateResponse(ExperienceCreate):
    experience_id: int
    model_config = ConfigDict(from_attributes=True)


class Experience(ExperienceCreateResponse):
    pass