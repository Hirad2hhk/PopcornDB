from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.Service.rating_service import RatingsService
from app.Repository.rating_repository import RatingsRepository
from Config.database import get_db


rating_router = APIRouter(
    prefix="/ratings",
    tags=["Ratings"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> RatingsService:
    return RatingsService(RatingsRepository(db))


@rating_router.get(
    "/{tconst}",
    summary="Get rating for a title",
    description="Retrieve the rating details (average rating, number of votes) for a given IMDb title identifier.",
)
async def get_rating(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0111161)", example="tt0111161"),
    service: RatingsService = Depends(get_service)
):
    return await service.get_rating(tconst)


@rating_router.get(
    "/top-rated/",
    summary="Get top-rated titles",
    description="Retrieve a list of the highest-rated titles, sorted by average rating and number of votes."
)
async def top_rated(
    service: RatingsService = Depends(get_service)
):
    return await service.get_top_rated()