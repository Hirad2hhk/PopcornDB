from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.Service.top_actors_service import TopActorsService
from Config.database import get_db


top_actors_router = APIRouter(
    prefix="/analytics/top-actors",
    tags=["Analytics"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> TopActorsService:
    return TopActorsService(db)


@top_actors_router.get(
    "/",
    summary="Get top actors",
    description=(
        "Retrieve a ranked list of top actors, based on metrics such as number of appearances, "
        "average ratings of titles, or other defined analytics."
    )
)
async def top_actors(
    service: TopActorsService = Depends(get_service)
):
    """
    Returns a list of actors ranked by their overall impact in the dataset.
    """
    return await service.get_top_actors()


@top_actors_router.get(
    "/debug",
    summary="Debug data counts",
    description="Get data counts to debug top actors query"
)
async def debug_data(
    service: TopActorsService = Depends(get_service)
):
    """
    Returns debug information about data availability.
    """
    return await service.debug_data_counts()


@top_actors_router.get(
    "/simple",
    summary="Get top actors with simple query",
    description="Get top actors with lower threshold for debugging"
)
async def top_actors_simple(
    service: TopActorsService = Depends(get_service)
):
    """
    Returns a list of actors with lower filtering threshold.
    """
    return await service.get_top_actors_simple()


@top_actors_router.get(
    "/test",
    summary="Basic data test",
    description="Test basic data retrieval to debug database connectivity"
)
async def test_data(
    service: TopActorsService = Depends(get_service)
):
    """
    Returns basic test data to verify database connectivity.
    """
    return await service.get_basic_test_data()


@top_actors_router.get(
    "/step-debug",
    summary="Step by step debugging",
    description="Debug the actor query step by step"
)
async def step_debug(
    service: TopActorsService = Depends(get_service)
):
    """
    Returns step-by-step debugging of the actor query.
    """
    return await service.get_step_by_step_actors()