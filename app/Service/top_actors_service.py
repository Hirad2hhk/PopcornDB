from sqlalchemy import func, desc
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.Model.title_principals import PrincipalCast
from app.Model.title_ratings import Rating
from app.Model.name_basics import Person

class TopActorsService:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_top_actors(self, min_votes: int = 100, limit: int = 10):
        try:
            # Build the query step by step to identify issues
            # Step 1: Get people who are in principal cast as actors
            base_query = select(
                Person.nconst,
                Person.primary_name
            ).join(
                PrincipalCast, Person.nconst == PrincipalCast.nconst
            ).where(
                PrincipalCast.category.in_(['actor', 'actress'])
            ).limit(limit)
            
            result = await self.session.execute(base_query)
            data = result.fetchall()
            return [{"nconst": row[0], "name": row[1]} for row in data]
        except Exception as e:
            return [{"error": str(e)}]

    async def debug_data_counts(self):
        """Debug method to check data availability"""
        # Count total people
        people_count = await self.session.execute(select(func.count(Person.nconst)))
        people_total = people_count.scalar()
        
        # Count total principal cast
        cast_count = await self.session.execute(select(func.count(PrincipalCast.tconst)))
        cast_total = cast_count.scalar()
        
        # Count ratings
        rating_count = await self.session.execute(select(func.count(Rating.title_id)))
        rating_total = rating_count.scalar()
        
        # Count actors specifically
        actor_count = await self.session.execute(
            select(func.count(PrincipalCast.tconst)).where(
                PrincipalCast.category.in_(['actor', 'actress'])
            )
        )
        actor_total = actor_count.scalar()
        
        # Get unique categories in PrincipalCast
        categories = await self.session.execute(
            select(PrincipalCast.category, func.count(PrincipalCast.category)).group_by(PrincipalCast.category)
        )
        category_counts = {category: count for category, count in categories.fetchall()}
        
        # Count ratings with different vote thresholds
        high_vote_ratings = await self.session.execute(
            select(func.count(Rating.title_id)).where(Rating.num_votes >= 1000)
        )
        high_vote_total = high_vote_ratings.scalar()
        
        low_vote_ratings = await self.session.execute(
            select(func.count(Rating.title_id)).where(Rating.num_votes >= 100)
        )
        low_vote_total = low_vote_ratings.scalar()
        
        # Test join between PrincipalCast and Rating
        joined_count = await self.session.execute(
            select(func.count(PrincipalCast.tconst)).select_from(
                PrincipalCast
            ).join(Rating, PrincipalCast.tconst == Rating.title_id)
        )
        joined_total = joined_count.scalar()
        
        return {
            "people_count": people_total,
            "cast_count": cast_total,
            "rating_count": rating_total,
            "actor_count": actor_total,
            "category_counts": category_counts,
            "ratings_with_1000_votes": high_vote_total,
            "ratings_with_100_votes": low_vote_total,
            "successful_joins": joined_total
        }

    async def get_top_actors_simple(self, min_votes: int = 100, limit: int = 10):
        """Simplified version with lower threshold for testing"""
        try:
            # Test the three-way join without aggregation first
            query = select(
                Person.nconst,
                Person.primary_name,
                Rating.average_rating
            ).select_from(Person).join(
                PrincipalCast, Person.nconst == PrincipalCast.nconst
            ).join(
                Rating, PrincipalCast.tconst == Rating.title_id
            ).where(
                PrincipalCast.category.in_(['actor', 'actress']),
                Rating.num_votes >= min_votes
            ).limit(limit)
            
            result = await self.session.execute(query)
            data = result.fetchall()
            return [{"nconst": row[0], "name": row[1], "rating": float(row[2])} for row in data]
        except Exception as e:
            return [{"error": str(e)}]

    async def get_basic_test_data(self):
        """Basic test to see if we can retrieve any data at all"""
        try:
            # Test 1: Get any 5 people
            people_query = select(Person.nconst, Person.primary_name).limit(5)
            people_result = await self.session.execute(people_query)
            people_data = [{"nconst": row[0], "name": row[1]} for row in people_result.fetchall()]
            
            # Test 2: Get any 5 principal cast entries
            cast_query = select(PrincipalCast.tconst, PrincipalCast.nconst, PrincipalCast.category).limit(5)
            cast_result = await self.session.execute(cast_query)
            cast_data = [{"tconst": row[0], "nconst": row[1], "category": row[2]} for row in cast_result.fetchall()]
            
            # Test 3: Get any 5 ratings
            rating_query = select(Rating.title_id, Rating.average_rating, Rating.num_votes).limit(5)
            rating_result = await self.session.execute(rating_query)
            rating_data = [{"title_id": row[0], "rating": row[1], "votes": row[2]} for row in rating_result.fetchall()]
            
            return {
                "people_sample": people_data,
                "cast_sample": cast_data,
                "rating_sample": rating_data
            }
        except Exception as e:
            return {"error": str(e)}

    async def get_step_by_step_actors(self):
        """Step by step debugging of the actor query"""
        try:
            # Step 1: Get actors only from PrincipalCast
            actors_query = select(PrincipalCast.nconst, PrincipalCast.category).where(
                PrincipalCast.category.in_(['actor', 'actress'])
            ).limit(5)
            actors_result = await self.session.execute(actors_query)
            actors_data = [{"nconst": row[0], "category": row[1]} for row in actors_result.fetchall()]
            
            # Step 2: Try to get all categories to see what exists
            all_categories_query = select(PrincipalCast.category).distinct().limit(20)
            all_categories_result = await self.session.execute(all_categories_query)
            all_categories = [row[0] for row in all_categories_result.fetchall()]
            
            return {
                "step1_actors_only": actors_data,
                "all_categories_found": all_categories,
                "message": "Basic actor query successful"
            }
        except Exception as e:
            return {"error": str(e)}