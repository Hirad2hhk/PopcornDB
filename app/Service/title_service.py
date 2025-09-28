from app.Repository.title_repository import TitleRepository
from app.Repository.rating_repository import RatingsRepository

class TitleService:
    def __init__(self, title_repo: TitleRepository, ratings_repo: RatingsRepository):
        self.title_repo = title_repo
        self.ratings_repo = ratings_repo

    async def get_title(self, tconst: str):
        title = await self.title_repo.get_by_id(tconst)
        rating = await self.ratings_repo.get_by_id(tconst)
        return {
            "title": title,
            "rating": rating
        }

    async def search_titles(self, query: str, limit: int = 20):
        return await self.title_repo.search_by_primary_title(query, limit)

    async def get_top_rated(self, min_votes: int = 1000, limit: int = 50):
        return await self.ratings_repo.get_top_rated(min_votes, limit)