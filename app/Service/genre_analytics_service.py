from sqlalchemy import func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_basics import Title
from app.Model.title_ratings import Rating

class GenreAnalyticsService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_average_rating_by_genre(self, min_votes: int = 1000):
        # Note: genres is a comma-separated string, so you’d need preprocessing
        query = select(
            Title.genres,
            func.avg(Rating.average_rating).label("avg_rating"),
            func.count(Title.tconst).label("num_titles")
        ).join(Rating, Title.tconst == Rating.title_id).where(Rating.num_votes >= min_votes).group_by(Title.genres)
        result = await self.session.execute(query)
        return result.fetchall()