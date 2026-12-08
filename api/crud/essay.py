from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Essay
from api.schemas import essay as essay_schema


async def create_essay(
    db: AsyncSession,
    post_id: int,
    essay_body: essay_schema.EssayCreate
):
    essay = Essay(
        post_id=post_id,
        **essay_body.model_dump()
    )

    db.add(essay)
    await db.commit()
    await db.refresh(essay)

    return essay


async def list_essays(
    db: AsyncSession,
    post_id: int
):
    result = await db.execute(
        select(Essay).where(
            Essay.post_id == post_id
        )
    )

    return result.scalars().all()


async def get_essay(
    db: AsyncSession,
    post_id: int,
    essay_id: int
):
    result = await db.execute(
        select(Essay).where(
            Essay.post_id == post_id,
            Essay.essay_id == essay_id
        )
    )

    return result.scalars().first()


async def update_essay(
    db: AsyncSession,
    post_id: int,
    essay_id: int,
    essay_body: essay_schema.EssayCreate
):
    essay = await get_essay(db, post_id, essay_id)

    if essay is None:
        return None

    for key, value in essay_body.model_dump().items():
        setattr(essay, key, value)

    await db.commit()
    await db.refresh(essay)

    return essay


async def delete_essay(
    db: AsyncSession,
    post_id: int,
    essay_id: int
):
    essay = await get_essay(db, post_id, essay_id)

    if essay is None:
        return False

    await db.delete(essay)
    await db.commit()

    return True