from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Certification
from api.schemas import certification as certification_schema


async def create_certification(
    db: AsyncSession,
    certification_body: certification_schema.CertificationCreate
):
    certification = Certification(**certification_body.model_dump())

    db.add(certification)
    await db.commit()
    await db.refresh(certification)

    return certification


async def list_certifications(db: AsyncSession):
    result = await db.execute(select(Certification))

    return result.scalars().all()


async def get_certification(
    db: AsyncSession,
    certification_id: int
):
    result = await db.execute(
        select(Certification).where(
            Certification.certification_id == certification_id
        )
    )

    return result.scalars().first()


async def update_certification(
    db: AsyncSession,
    certification_id: int,
    certification_body: certification_schema.CertificationCreate
):
    certification = await get_certification(db, certification_id)

    if certification is None:
        return None

    for key, value in certification_body.model_dump().items():
        setattr(certification, key, value)

    await db.commit()
    await db.refresh(certification)

    return certification


async def delete_certification(
    db: AsyncSession,
    certification_id: int
):
    certification = await get_certification(db, certification_id)

    if certification is None:
        return False

    await db.delete(certification)
    await db.commit()

    return True