from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class LanguageBase(BaseModel):
    test_name: str = Field(..., min_length=1)
    score: float | None = Field(None, ge=0)
    grade: str | None = None
    test_date: date
    expiration_date: date | None = None


class LanguageCreate(LanguageBase):
    pass


class LanguageCreateResponse(LanguageCreate):
    language_id: int
    model_config = ConfigDict(from_attributes=True)


class Language(LanguageCreateResponse):
    pass