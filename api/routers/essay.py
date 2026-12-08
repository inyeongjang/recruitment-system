from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import essay as essay_schema
from api.crud import essay as essay_crud
from api.crud import post as post_crud

router = APIRouter(tags=["Essay"])


@router.get(
    "/posts/{post_id}/essays",
    response_model=list[essay_schema.Essay]
)
async def list_essays(
    post_id: int,
    db: AsyncSession = Depends(get_db)
):
    post = await post_crud.get_post(db, post_id)

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return await essay_crud.list_essays(db, post_id)


@router.get(
    "/posts/{post_id}/essays/{essay_id}",
    response_model=essay_schema.Essay
)
async def get_essay(
    post_id: int,
    essay_id: int,
    db: AsyncSession = Depends(get_db)
):
    essay = await essay_crud.get_essay(
        db, post_id, essay_id
    )

    if essay is None:
        raise HTTPException(
            status_code=404,
            detail="Essay not found"
        )

    return essay


@router.post(
    "/posts/{post_id}/essays",
    response_model=essay_schema.EssayCreateResponse,
    status_code=201
)
async def create_essay(
    post_id: int,
    essay_body: essay_schema.EssayCreate,
    db: AsyncSession = Depends(get_db)
):
    post = await post_crud.get_post(db, post_id)

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return await essay_crud.create_essay(
        db, post_id, essay_body
    )


@router.put(
    "/posts/{post_id}/essays/{essay_id}",
    response_model=essay_schema.EssayCreateResponse
)
async def update_essay(
    post_id: int,
    essay_id: int,
    essay_body: essay_schema.EssayCreate,
    db: AsyncSession = Depends(get_db)
):
    essay = await essay_crud.update_essay(
        db, post_id, essay_id, essay_body
    )

    if essay is None:
        raise HTTPException(
            status_code=404,
            detail="Essay not found"
        )

    return essay


@router.delete(
    "/posts/{post_id}/essays/{essay_id}",
    status_code=204
)
async def delete_essay(
    post_id: int,
    essay_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await essay_crud.delete_essay(
        db, post_id, essay_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Essay not found"
        )

    return Response(status_code=204)