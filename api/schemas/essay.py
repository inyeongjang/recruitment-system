from pydantic import BaseModel, Field, ConfigDict


class EssayBase(BaseModel):
    question: str = Field(..., min_length=1)
    answer: str | None = None
    character_limit: int | None = Field(None, gt=0)


class EssayCreate(EssayBase):
    pass


class EssayCreateResponse(EssayCreate):
    essay_id: int
    post_id: int
    model_config = ConfigDict(from_attributes=True)


class Essay(EssayCreateResponse):
    pass