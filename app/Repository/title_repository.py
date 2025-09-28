from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_basics import Title

class TitleRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, tconst: str) -> Title | None:
        result = await self.session.execute(
            select(Title).where(Title.tconst == tconst)
        )
        return result.scalar_one_or_none()

    async def list_all(self, limit: int = 100, offset: int = 0):
        result = await self.session.execute(
            select(Title).offset(offset).limit(limit)
        )
        return result.scalars().all()
        	
    async def search_by_primary_title(self, title: str, limit: int = 20):
        query = select(Title).where(Title.primary_title.ilike(f"%{title}%")).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()