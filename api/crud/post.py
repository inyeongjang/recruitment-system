from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from api.models import Post
from api.schemas import post as post_schema


async def create_post(
    db: AsyncSession,
    post_body: post_schema.PostCreate
):
    post = Post(**post_body.model_dump())

    db.add(post)
    await db.commit()
    await db.refresh(post)

    return post


async def list_posts(db: AsyncSession):
    result = await db.execute(select(Post))

    return result.scalars().all()


async def get_post(
    db: AsyncSession,
    post_id: int
):
    result = await db.execute(
        select(Post).where(
            Post.post_id == post_id
        )
    )

    return result.scalars().first()


async def update_post(
    db: AsyncSession,
    post_id: int,
    post_body: post_schema.PostCreate
):
    post = await get_post(db, post_id)

    if post is None:
        return None

    for key, value in post_body.model_dump().items():
        setattr(post, key, value)

    await db.commit()
    await db.refresh(post)

    return post


async def delete_post(
    db: AsyncSession,
    post_id: int
):
    post = await get_post(db, post_id)

    if post is None:
        return False

    await db.delete(post)
    await db.commit()

    return True