from fastapi import APIRouter, Depends,Path
from sqlalchemy.ext.asyncio import AsyncSession
from app.Service.crew_service import CrewService
from app.Repository.crew_repository import CrewRepository
from app.Repository.person_repository import NameRepository
from Config.database import get_db

crew_router = APIRouter(
    prefix="/crew",
    tags=["Crew"],
    responses={404: {"description": "Not found"}}
)

def get_service(db: AsyncSession = Depends(get_db)) -> CrewService:
    return CrewService(CrewRepository(db), NameRepository(db))


@crew_router.get(
    "/title/{tconst}",
    summary="Get crew for a title",
    description="Retrieve all crew members (directors, writers, etc.) for a given IMDb title identifier."
)
async def crew_for_title(
    tconst: str = Path(..., description="IMDb title identifier (e.g., tt0111161)", example="tt0111161"),
    service: CrewService = Depends(get_service)
):
    return await service.get_crew_for_title(tconst)


@crew_router.get(
    "/director/{nconst}",
    summary="Get titles by director",
    description="Retrieve all titles directed by a given person using their IMDb person identifier.",
)
async def titles_by_director(
    nconst: str = Path(..., description="IMDb person identifier (e.g., nm0000233)", example="nm0000233"),
    service: CrewService = Depends(get_service)
):
    return await service.get_titles_by_director(nconst)


@crew_router.get(
    "/writer/{nconst}",
    summary="Get titles by writer",
    description="Retrieve all titles written by a given person using their IMDb person identifier."
)
async def titles_by_writer(
    nconst: str = Path(..., description="IMDb person identifier (e.g., nm0634240)", example="nm0634240"),
    service: CrewService = Depends(get_service)
):
    return await service.get_titles_by_writer(nconst)