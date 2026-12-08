from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from api.database import get_db
from api.schemas import certification as certification_schema
from api.crud import certification as certification_crud

router = APIRouter(tags=["Certification"])


@router.get(
    "/certifications",
    response_model=list[certification_schema.Certification]
)
async def list_certifications(
    db: AsyncSession = Depends(get_db)
):
    return await certification_crud.list_certifications(db)


@router.get(
    "/certifications/{certification_id}",
    response_model=certification_schema.Certification
)
async def get_certification(
    certification_id: int,
    db: AsyncSession = Depends(get_db)
):
    certification = await certification_crud.get_certification(
        db, certification_id
    )

    if certification is None:
        raise HTTPException(
            status_code=404,
            detail="Certification not found"
        )

    return certification


@router.post(
    "/certifications",
    response_model=certification_schema.CertificationCreateResponse,
    status_code=201
)
async def create_certification(
    certification_body: certification_schema.CertificationCreate,
    db: AsyncSession = Depends(get_db)
):
    return await certification_crud.create_certification(
        db, certification_body
    )


@router.put(
    "/certifications/{certification_id}",
    response_model=certification_schema.CertificationCreateResponse
)
async def update_certification(
    certification_id: int,
    certification_body: certification_schema.CertificationCreate,
    db: AsyncSession = Depends(get_db)
):
    certification = await certification_crud.update_certification(
        db, certification_id, certification_body
    )

    if certification is None:
        raise HTTPException(
            status_code=404,
            detail="Certification not found"
        )

    return certification


@router.delete(
    "/certifications/{certification_id}",
    status_code=204
)
async def delete_certification(
    certification_id: int,
    db: AsyncSession = Depends(get_db)
):
    deleted = await certification_crud.delete_certification(
        db, certification_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Certification not found"
        )

    return Response(status_code=204)