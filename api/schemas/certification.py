from datetime import date
from pydantic import BaseModel, Field, ConfigDict


class CertificationBase(BaseModel):
    name: str = Field(..., min_length=1)
    issuer: str
    acquired_date: date
    expiration_date: date | None = None
    certificate_number: str | None = None


class CertificationCreate(CertificationBase):
    pass


class CertificationCreateResponse(CertificationCreate):
    certification_id: int
    model_config = ConfigDict(from_attributes=True)


class Certification(CertificationCreateResponse):
    pass