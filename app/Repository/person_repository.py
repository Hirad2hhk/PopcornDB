from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.name_basics import Person

class NameRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, nconst: str) -> Person| None:
        result = await self.session.execute(
            select(Person).where(Person.nconst == nconst)
        )
        return result.scalar_one_or_none()

    async def search_by_name(self, name: str, limit: int = 20):
        query = select(Person).where(Person.primary_name.ilike(f"%{name}%")).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()

    async def list_known_for_titles(self, nconst: str):
        person = await self.get_by_id(nconst)
        if person and person.known_for_titles:
            return person.known_for_titles.split(",")
        return []