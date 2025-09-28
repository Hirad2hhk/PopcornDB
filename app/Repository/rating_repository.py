from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_ratings import Rating

class RatingsRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, tconst: str) -> Rating | None:
        result = await self.session.execute(
            select(Rating).where(Rating.title_id == tconst)
        )
        return result.scalar_one_or_none()

    async def get_top_rated(self, min_votes: int = 1000, limit: int = 50):
        query = select(Rating).where(Rating.num_votes >= min_votes).order_by(Rating.average_rating.desc()).limit(limit)
        result = await self.session.execute(query)
        return result.scalars().all()