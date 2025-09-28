from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.Service.genre_analytics_service import GenreAnalyticsService
from Config.database import get_db

genre_analytics_router = APIRouter(
    prefix="/analytics/genres",
    tags=["Analytics"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> GenreAnalyticsService:
    return GenreAnalyticsService(db)


@genre_analytics_router.get(
    "/",
    summary="Get average rating by genre",
    description=(
        "Compute and return the average rating for each genre "
        "across all titles in the dataset."
    )
)

async def average_by_genre(
    service: GenreAnalyticsService = Depends(get_service)
):
    """
    Retrieve aggregated rating statistics grouped by genre.
    Useful for analytics and insights.
    """
    return await service.get_average_rating_by_genre()