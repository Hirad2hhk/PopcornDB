from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_principals import PrincipalCast

class CastRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_title(self, tconst: str):
        result = await self.session.execute(
            select(PrincipalCast).where(PrincipalCast.tconst == tconst)
        )
        return result.scalars().all()

    async def get_by_person(self, nconst: str):
        result = await self.session.execute(
            select(PrincipalCast).where(PrincipalCast.nconst == nconst)
        )
        return result.scalars().all()

    async def get_by_title_ordered(self, tconst: str, limit: int = 5):
        query = select(PrincipalCast).where(PrincipalCast.tconst == tconst).order_by(PrincipalCast.ordering.asc()).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()