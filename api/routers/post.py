from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import post as post_schema
from api.crud import post as post_crud

router = APIRouter(tags=["Post"])


@router.get(
    "/posts",
    response_model=list[post_schema.Post]
)
async def list_posts(
    db: AsyncSession = Depends(get_db)
):
    return await post_crud.list_posts(db)


@router.get(
    "/posts/{post_id}",
    response_model=post_schema.Post
)
async def get_post(
    post_id: int,
    db: AsyncSession = Depends(get_db)
):
    post = await post_crud.get_post(
        db, post_id
    )

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post


@router.post(
    "/posts",
    response_model=post_schema.PostCreateResponse,
    status_code=201
)
async def create_post(
    post_body: post_schema.PostCreate,
    db: AsyncSession = Depends(get_db)
):
    return await post_crud.create_post(
        db, post_body
    )


@router.put(
    "/posts/{post_id}",
    response_model=post_schema.PostCreateResponse
)
async def update_post(
    post_id: int,
    post_body: post_schema.PostCreate,
    db: AsyncSession = Depends(get_db)
):
    post = await post_crud.update_post(
        db, post_id, post_body
    )

    if post is None:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post


@router.delete(
    "/posts/{post_id}",
    status_code=204
)
async def delete_post(
    post_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await post_crud.delete_post(
        db, post_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return Response(status_code=204)