from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class PostBase(BaseModel):
    company_name: str = Field(..., min_length=1)
    position: str = Field(..., min_length=1)
    deadline: date | None = None
    status: str = "지원 예정"
    url: str | None = None
    description: str | None = None


class PostCreate(PostBase):
    pass


class PostCreateResponse(PostCreate):
    post_id: int
    model_config = ConfigDict(from_attributes=True)


class Post(PostCreateResponse):
    pass