from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class AwardBase(BaseModel):
    name: str = Field(..., min_length=1)
    organization: str
    award_date: date
    description: str | None = None


class AwardCreate(AwardBase):
    pass


class AwardCreateResponse(AwardCreate):
    award_id: int
    model_config = ConfigDict(from_attributes=True)


class Award(AwardCreateResponse):
    pass