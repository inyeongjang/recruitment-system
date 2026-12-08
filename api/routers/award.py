from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import award as award_schema
from api.crud import award as award_crud

router = APIRouter(tags=["Award"])


@router.get(
    "/awards",
    response_model=list[award_schema.Award]
)
async def list_awards(
    db: AsyncSession = Depends(get_db)
):
    return await award_crud.list_awards(db)


@router.get(
    "/awards/{award_id}",
    response_model=award_schema.Award
)
async def get_award(
    award_id: int,
    db: AsyncSession = Depends(get_db)
):
    award = await award_crud.get_award(
        db, award_id
    )

    if award is None:
        raise HTTPException(
            status_code=404,
            detail="Award not found"
        )

    return award


@router.post(
    "/awards",
    response_model=award_schema.AwardCreateResponse,
    status_code=201
)
async def create_award(
    award_body: award_schema.AwardCreate,
    db: AsyncSession = Depends(get_db)
):
    return await award_crud.create_award(
        db, award_body
    )


@router.put(
    "/awards/{award_id}",
    response_model=award_schema.AwardCreateResponse
)
async def update_award(
    award_id: int,
    award_body: award_schema.AwardCreate,
    db: AsyncSession = Depends(get_db)
):
    award = await award_crud.update_award(
        db, award_id, award_body
    )

    if award is None:
        raise HTTPException(
            status_code=404,
            detail="Award not found"
        )

    return award


@router.delete(
    "/awards/{award_id}",
    status_code=204
)
async def delete_award(
    award_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await award_crud.delete_award(
        db, award_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Award not found"
        )

    return Response(status_code=204)