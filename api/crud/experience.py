from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Experience
from api.schemas import experience as experience_schema


async def create_experience(
    db: AsyncSession,
    experience_body: experience_schema.ExperienceCreate
):
    experience = Experience(**experience_body.model_dump())

    db.add(experience)
    await db.commit()
    await db.refresh(experience)

    return experience


async def list_experiences(db: AsyncSession):
    result = await db.execute(select(Experience))

    return result.scalars().all()


async def get_experience(
    db: AsyncSession,
    experience_id: int
):
    result = await db.execute(
        select(Experience).where(
            Experience.experience_id == experience_id
        )
    )

    return result.scalars().first()


async def update_experience(
    db: AsyncSession,
    experience_id: int,
    experience_body: experience_schema.ExperienceCreate
):
    experience = await get_experience(db, experience_id)

    if experience is None:
        return None

    for key, value in experience_body.model_dump().items():
        setattr(experience, key, value)

    await db.commit()
    await db.refresh(experience)

    return experience


async def delete_experience(
    db: AsyncSession,
    experience_id: int
):
    experience = await get_experience(db, experience_id)

    if experience is None:
        return False

    await db.delete(experience)
    await db.commit()

    return True