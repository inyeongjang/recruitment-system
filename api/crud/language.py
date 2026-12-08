from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Language
from api.schemas import language as language_schema


async def create_language(
    db: AsyncSession,
    language_body: language_schema.LanguageCreate
):
    language = Language(**language_body.model_dump())

    db.add(language)
    await db.commit()
    await db.refresh(language)

    return language


async def list_languages(db: AsyncSession):
    result = await db.execute(select(Language))

    return result.scalars().all()


async def get_language(
    db: AsyncSession,
    language_id: int
):
    result = await db.execute(
        select(Language).where(
            Language.language_id == language_id
        )
    )

    return result.scalars().first()


async def update_language(
    db: AsyncSession,
    language_id: int,
    language_body: language_schema.LanguageCreate
):
    language = await get_language(db, language_id)

    if language is None:
        return None

    for key, value in language_body.model_dump().items():
        setattr(language, key, value)

    await db.commit()
    await db.refresh(language)

    return language


async def delete_language(
    db: AsyncSession,
    language_id: int
):
    language = await get_language(db, language_id)

    if language is None:
        return False

    await db.delete(language)
    await db.commit()

    return True