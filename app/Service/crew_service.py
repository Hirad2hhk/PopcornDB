from app.Repository.crew_repository import CrewRepository
from app.Repository.person_repository import NameRepository

class CrewService:
    def __init__(self, crew_repo: CrewRepository, name_repo: NameRepository):
        self.crew_repo = crew_repo
        self.name_repo = name_repo

    async def get_crew_for_title(self, tconst: str):
        crew = await self.crew_repo.get_by_title(tconst)
        if not crew:
            return None

        directors = [await self.name_repo.get_by_id(n) for n in crew.directors.split(",")] if crew.directors else []
        writers = [await self.name_repo.get_by_id(n) for n in crew.writers.split(",")] if crew.writers else []

        return {
            "directors": directors,
            "writers": writers
        }

    async def get_titles_by_director(self, nconst: str):
        return await self.crew_repo.get_by_director(nconst)

    async def get_titles_by_writer(self, nconst: str):
        return await self.crew_repo.get_by_writer(nconst)