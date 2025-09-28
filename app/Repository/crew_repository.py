from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_crew import Crew

class CrewRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_title(self, tconst: str) -> Crew | None:
        result = await self.session.execute(
            select(Crew).where(Crew.tconst == tconst)
        )
        return result.scalar_one_or_none()

    async def get_by_director(self, nconst: str):
        result = await self.session.execute(
            select(Crew).where(Crew.directors.like(f"%{nconst}%"))
        )
        return result.scalars().all()

    async def get_by_writer(self, nconst: str):
        result = await self.session.execute(
            select(Crew).where(Crew.writers.like(f"%{nconst}%"))
        )
        return result.scalars().all()