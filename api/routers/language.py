from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import language as language_schema
from api.crud import language as language_crud

router = APIRouter(tags=["Language"])


@router.get(
    "/languages",
    response_model=list[language_schema.Language]
)
async def list_languages(
    db: AsyncSession = Depends(get_db)
):
    return await language_crud.list_languages(db)


@router.get(
    "/languages/{language_id}",
    response_model=language_schema.Language
)
async def get_language(
    language_id: int,
    db: AsyncSession = Depends(get_db)
):
    language = await language_crud.get_language(
        db, language_id
    )

    if language is None:
        raise HTTPException(
            status_code=404,
            detail="Language not found"
        )

    return language


@router.post(
    "/languages",
    response_model=language_schema.LanguageCreateResponse,
    status_code=201
)
async def create_language(
    language_body: language_schema.LanguageCreate,
    db: AsyncSession = Depends(get_db)
):
    return await language_crud.create_language(
        db, language_body
    )


@router.put(
    "/languages/{language_id}",
    response_model=language_schema.LanguageCreateResponse
)
async def update_language(
    language_id: int,
    language_body: language_schema.LanguageCreate,
    db: AsyncSession = Depends(get_db)
):
    language = await language_crud.update_language(
        db, language_id, language_body
    )

    if language is None:
        raise HTTPException(
            status_code=404,
            detail="Language not found"
        )

    return language


@router.delete(
    "/languages/{language_id}",
    status_code=204
)
async def delete_language(
    language_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await language_crud.delete_language(
        db, language_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Language not found"
        )

    return Response(status_code=204)