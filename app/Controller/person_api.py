from fastapi import APIRouter, Depends, Path, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.Service.person_service import PersonService
from app.Repository.person_repository import NameRepository
from app.Repository.cast_repository import CastRepository
from app.Repository.title_repository import TitleRepository
from Config.database import get_db

person_router = APIRouter(
    prefix="/persons",
    tags=["Persons"],
    responses={404: {"description": "Not found"}}
)


def get_service(db: AsyncSession = Depends(get_db)) -> PersonService:
    return PersonService(NameRepository(db), CastRepository(db), TitleRepository(db))


@person_router.get(
    "/{nconst}",
    summary="Get person details",
    description="Retrieve detailed information about a person using their IMDb identifier.",
)
async def get_person(
    nconst: str = Path(..., description="IMDb person identifier (e.g., nm0000209)", example="nm0000209"),
    service: PersonService = Depends(get_service)
):
    return await service.get_person(nconst)


@person_router.get(
    "/search/",
    summary="Search for people",
    description="Search for people by name. Returns a list of matching IMDb persons.",
)
async def search_people(
    q: str = Query(..., description="Search query string (full or partial name)", example="Morgan Freeman"),
    service: PersonService = Depends(get_service)
):
    return await service.search_people(q)


@person_router.get(
    "/{nconst}/known-for",
    summary="Get 'known for' titles",
    description="Retrieve the most notable titles a person is known for, based on their IMDb profile.",
)
async def known_for(
    nconst: str = Path(..., description="IMDb person identifier (e.g., nm0000209)", example="nm0000209"),
    service: PersonService = Depends(get_service)
):
    return await service.get_known_for(nconst)