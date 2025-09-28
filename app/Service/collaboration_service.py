from sqlalchemy import func, desc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_principals import TitlePrincipals
from app.Model.title_crew import TitleCrew
from app.Model.name_basics import NameBasics

class CollaborationService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_top_director_actor_pairs(self, limit: int = 10):
        # directors is stored as comma-separated nconsts, so needs preprocessing
        query = select(
            TitleCrew.directors,
            TitlePrincipals.nconst,
            func.count(TitlePrincipals.tconst).label("num_collabs"),
        ).join(TitlePrincipals, TitleCrew.tconst == TitlePrincipals.tconst).where(TitlePrincipals.category == "actor").group_by(TitleCrew.directors, TitlePrincipals.nconst).order_by(desc("num_collabs")).limit(limit)
        result = await self.session.execute(query)
        return result.fetchall()