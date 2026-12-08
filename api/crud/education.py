from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Education
from api.schemas import education as education_schema


async def create_education(
    db: AsyncSession,
    education_body: education_schema.EducationCreate
):
    education = Education(**education_body.model_dump())

    db.add(education)
    await db.commit()
    await db.refresh(education)

    return education


async def list_educations(db: AsyncSession):
    result = await db.execute(select(Education))

    return result.scalars().all()


async def get_education(
    db: AsyncSession,
    education_id: int
):
    result = await db.execute(
        select(Education).where(
            Education.education_id == education_id
        )
    )

    return result.scalars().first()


async def update_education(
    db: AsyncSession,
    education_id: int,
    education_body: education_schema.EducationCreate
):
    education = await get_education(db, education_id)

    if education is None:
        return None

    for key, value in education_body.model_dump().items():
        setattr(education, key, value)

    await db.commit()
    await db.refresh(education)

    return education


async def delete_education(
    db: AsyncSession,
    education_id: int
):
    education = await get_education(db, education_id)

    if education is None:
        return False

    await db.delete(education)
    await db.commit()

    return True