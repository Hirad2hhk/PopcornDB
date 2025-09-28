from fastapi import FastAPI
from app.Controller import (
    cast_api, title_api, person_api, cast_router, crew_api, rating_api,
    title_detail_api, top_actors_api, genre_analytics_api
)

app = FastAPI(title="IMDb API Clone")

# Include routers
app.include_router(title_api.title_router)
app.include_router(person_api.person_router)
app.include_router(cast_api.cast_router)
app.include_router(crew_api.crew_router)
app.include_router(rating_api.rating_router)
app.include_router(title_detail_api.title_detail_router)
app.include_router(top_actors_api.top_actors_router)
app.include_router(genre_analytics_api.genre_analytics_router)