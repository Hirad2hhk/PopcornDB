from app.Repository.rating_repository import RatingsRepository

class RatingsService:
    def __init__(self, ratings_repo: RatingsRepository):
        self.ratings_repo = ratings_repo

    async def get_rating(self, tconst: str):
        return await self.ratings_repo.get_by_id(tconst)

    async def get_top_rated(self, min_votes: int = 1000, limit: int = 50):
        return await self.ratings_repo.get_top_rated(min_votes, limit)