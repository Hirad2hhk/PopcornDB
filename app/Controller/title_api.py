from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.Service.title_service import TitleService
from app.Repository.title_repository import TitleRepository
from app.Repository.rating_repository import RatingsRepository
from Config.database import get_db


title_router = APIRouter(
    prefix="/titles",
    tags=["Titles"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> TitleService:
    return TitleService(TitleRepository(db), RatingsRepository(db))


@title_router.get(
    "/{tconst}",
    summary="Get title details",
    description="Retrieve detailed information about a title using its IMDb identifier.",
)
async def get_title(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0133093)", example="tt0133093"),
    service: TitleService = Depends(get_service)
):
    return await service.get_title(tconst)


@title_router.get(
    "/search/",
    summary="Search titles",
    description="Search for titles by keyword. Returns a list of matching titles."
)
async def search_titles(
    q: str = Query(..., description="Search query string (full or partial title)", example="The Matrix"),
    service: TitleService = Depends(get_service)
):
    return await service.search_titles(q)


@title_router.get(
    "/top-rated/",
    summary="Get top-rated titles",
    description="Retrieve a list of the highest-rated titles, sorted by average rating and number of votes."
)
async def top_rated(
    service: TitleService = Depends(get_service)
):
    return await service.get_top_rated()