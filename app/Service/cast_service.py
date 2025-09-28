from app.Repository.cast_repository import CastRepository
from app.Repository.title_repository import TitleRepository
from app.Repository.person_repository import NameRepository

class CastService:
    def __init__(self, cast_repo: CastRepository, title_repo: TitleRepository, name_repo: NameRepository):
        self.cast_repo = cast_repo
        self.title_repo = title_repo
        self.name_repo = name_repo

    async def get_cast_for_title(self, tconst: str):
        cast_entries = await self.cast_repo.get_by_title(tconst)
    
        result = []
        for cast in cast_entries:
            person = await self.name_repo.get_by_id(cast.nconst)
            result.append({
                "person": person,
                "category": cast.category,
                "job": cast.job,
                "characters": cast.characters,
            })
        return result
    
    async def get_titles_for_person(self, nconst: str):
        entries = await self.cast_repo.get_by_person(nconst)
        return [
            {
                "title": await self.title_repo.get_by_id(entry.tconst),
                "category": entry.category,
                "job": entry.job,
                "characters": entry.characters,
            }
            for entry in entries
        ]

    async def get_top_billed_cast(self, tconst: str, limit: int = 5):
        cast_entries = await self.cast_repo.get_by_title_ordered(tconst, limit)
        return [
            {
                "person": await self.name_repo.get_by_id(cast.nconst),
                "characters": cast.characters,
            }
            for cast in cast_entries
        ]