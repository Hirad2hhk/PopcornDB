from app.Repository.person_repository import NameRepository
from app.Repository.cast_repository import CastRepository
from app.Repository.title_repository import TitleRepository

class PersonService:
    def __init__(self, name_repo: NameRepository, cast_repo: CastRepository, title_repo: TitleRepository):
        self.name_repo = name_repo
        self.cast_repo = cast_repo
        self.title_repo = title_repo

    async def get_person(self, nconst: str):
        return await self.name_repo.get_by_id(nconst)

    async def search_people(self, name: str, limit: int = 20):
        return await self.name_repo.search_by_name(name, limit)

    async def get_known_for(self, nconst: str):
        known_titles = await self.name_repo.list_known_for_titles(nconst)
        return [await self.title_repo.get_by_id(t) for t in known_titles]