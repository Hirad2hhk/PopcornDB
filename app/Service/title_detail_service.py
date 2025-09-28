from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import joinedload
from app.Model.title_basics import Title
from app.Model.title_ratings import Rating
from app.Model.title_crew import Crew
from app.Model.title_principals import PrincipalCast
from app.Model.name_basics import Person

class TitleDetailsService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_full_title_details(self, tconst: str):
        # Get title + rating in one query
        query = select(Title, Rating).join(Rating, Title.tconst == Rating.title_id, isouter=True).where(Title.tconst == tconst)
        result = await self.session.execute(query)
        row = result.first()
        if not row:
            return None
        title, rating = row

        # Get crew
        crew_query = select(Crew).where(Crew.tconst == tconst)
        crew_result = await self.session.execute(crew_query)
        crew = crew_result.scalar_one_or_none()

        # Get cast + people in one query
        cast_query = select(PrincipalCast, Person).join(Person, PrincipalCast.nconst == Person.nconst).where(PrincipalCast.tconst == tconst).order_by(PrincipalCast.ordering)
        cast_result = await self.session.execute(cast_query)
        cast = [
            {
                "person": person,
                "category": principal.category,
                "job": principal.job,
                "characters": principal.characters,
            }
            for principal, person in cast_result.fetchall()
        ]

        return {
            "title": title,
            "rating": rating,
            "crew": crew,
            "cast": cast,
        }