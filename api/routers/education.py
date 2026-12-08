from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import education as education_schema
from api.crud import education as education_crud

router = APIRouter(tags=["Education"])


@router.get(
    "/educations",
    response_model=list[education_schema.Education]
)
async def list_educations(
    db: AsyncSession = Depends(get_db)
):
    return await education_crud.list_educations(db)


@router.get(
    "/educations/{education_id}",
    response_model=education_schema.Education
)
async def get_education(
    education_id: int,
    db: AsyncSession = Depends(get_db)
):
    education = await education_crud.get_education(
        db, education_id
    )

    if education is None:
        raise HTTPException(
            status_code=404,
            detail="Education not found"
        )

    return education


@router.post(
    "/educations",
    response_model=education_schema.EducationCreateResponse,
    status_code=201
)
async def create_education(
    education_body: education_schema.EducationCreate,
    db: AsyncSession = Depends(get_db)
):
    return await education_crud.create_education(
        db, education_body
    )


@router.put(
    "/educations/{education_id}",
    response_model=education_schema.EducationCreateResponse
)
async def update_education(
    education_id: int,
    education_body: education_schema.EducationCreate,
    db: AsyncSession = Depends(get_db)
):
    education = await education_crud.update_education(
        db, education_id, education_body
    )

    if education is None:
        raise HTTPException(
            status_code=404,
            detail="Education not found"
        )

    return education


@router.delete(
    "/educations/{education_id}",
    status_code=204
)
async def delete_education(
    education_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await education_crud.delete_education(
        db, education_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Education not found"
        )

    return Response(status_code=204)