from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import experience as experience_schema
from api.crud import experience as experience_crud

router = APIRouter(tags=["Experience"])


@router.get(
    "/experiences",
    response_model=list[experience_schema.Experience]
)
async def list_experiences(
    db: AsyncSession = Depends(get_db)
):
    return await experience_crud.list_experiences(db)


@router.get(
    "/experiences/{experience_id}",
    response_model=experience_schema.Experience
)
async def get_experience(
    experience_id: int,
    db: AsyncSession = Depends(get_db)
):
    experience = await experience_crud.get_experience(
        db, experience_id
    )

    if experience is None:
        raise HTTPException(
            status_code=404,
            detail="Experience not found"
        )

    return experience


@router.post(
    "/experiences",
    response_model=experience_schema.ExperienceCreateResponse,
    status_code=201
)
async def create_experience(
    experience_body: experience_schema.ExperienceCreate,
    db: AsyncSession = Depends(get_db)
):
    return await experience_crud.create_experience(
        db, experience_body
    )


@router.put(
    "/experiences/{experience_id}",
    response_model=experience_schema.ExperienceCreateResponse
)
async def update_experience(
    experience_id: int,
    experience_body: experience_schema.ExperienceCreate,
    db: AsyncSession = Depends(get_db)
):
    experience = await experience_crud.update_experience(
        db, experience_id, experience_body
    )

    if experience is None:
        raise HTTPException(
            status_code=404,
            detail="Experience not found"
        )

    return experience


@router.delete(
    "/experiences/{experience_id}",
    status_code=204
)
async def delete_experience(
    experience_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await experience_crud.delete_experience(
        db, experience_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Experience not found"
        )

    return Response(status_code=204)