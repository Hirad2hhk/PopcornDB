from fastapi import APIRouter, Depends, Path
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from Config.database import get_db
from app.Service.crew_service import CrewService
from app.Service.cast_service import CastService
from app.Repository.cast_repository import CastRepository
from app.Repository.person_repository import  NameRepository
from app.Repository.title_repository import TitleRepository
from app.Repository.crew_repository import  CrewRepository

cast_router = APIRouter(prefix="/cast", tags=["Cast"])

def get_service(db: AsyncSession = Depends(get_db)) -> CastService:
    return CastService(CastRepository(db), TitleRepository(db), NameRepository(db))



@cast_router.get(
    "/title/{tconst}",
    summary="Get full cast for a title",
    description="Retrieve the complete cast list (actors, crew, etc.) for a given IMDb title identifier.",
)
async def cast_for_title(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0111161)", example="tt0111161"),
    service: CastService = Depends(get_service)
):
    return await service.get_cast_for_title(tconst)

@cast_router.get(
    "/person/{nconst}",
    summary="Get titles for a person",
    description="Retrieve all titles associated with a given IMDb person identifier.",
)
async def titles_for_person(
    nconst: str = Path(..., description="IMDb person identifier (e.g., nm0000209)", example="nm0000209"),
    service: CastService = Depends(get_service)
):
    return await service.get_titles_for_person(nconst)


@cast_router.get(
    "/title/{tconst}/top",
    summary="Get top billed cast",
    description="Retrieve only the top-billed cast members for a given IMDb title identifier.",
)
async def top_billed_cast(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0133093)", example="tt0133093"),
    service: CastService = Depends(get_service)
):
    return await service.get_top_billed_cast(tconst)