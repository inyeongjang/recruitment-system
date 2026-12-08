from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Award
from api.schemas import award as award_schema


async def create_award(
    db: AsyncSession,
    award_body: award_schema.AwardCreate
):
    award = Award(**award_body.model_dump())

    db.add(award)
    await db.commit()
    await db.refresh(award)

    return award


async def list_awards(db: AsyncSession):
    result = await db.execute(select(Award))

    return result.scalars().all()


async def get_award(
    db: AsyncSession,
    award_id: int
):
    result = await db.execute(
        select(Award).where(
            Award.award_id == award_id
        )
    )

    return result.scalars().first()


async def update_award(
    db: AsyncSession,
    award_id: int,
    award_body: award_schema.AwardCreate
):
    award = await get_award(db, award_id)

    if award is None:
        return None

    for key, value in award_body.model_dump().items():
        setattr(award, key, value)

    await db.commit()
    await db.refresh(award)

    return award


async def delete_award(
    db: AsyncSession,
    award_id: int
):
    award = await get_award(db, award_id)

    if award is None:
        return False

    await db.delete(award)
    await db.commit()

    return True