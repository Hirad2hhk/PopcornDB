from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession

from app.Service.title_detail_service import TitleDetailsService
from Config.database import get_db


title_detail_router = APIRouter(
    prefix="/title-details",
    tags=["Title Details"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> TitleDetailsService:
    return TitleDetailsService(db)


@title_detail_router.get(
    "/{tconst}",
    summary="Get full title details",
    description=(
        "Retrieve complete details for a given IMDb title identifier, "
        "including metadata, ratings, cast, crew, and genres."
    )
)
async def full_details(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0468569)", example="tt0468569"),
    service: TitleDetailsService = Depends(get_service)
):
    return await service.get_full_title_details(tconst)