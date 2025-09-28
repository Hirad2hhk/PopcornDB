from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from Config import Base

class Title(Base):
    __tablename__ = "titles"

    tconst = Column(String, primary_key=True)
    title_type = Column("titleType", String)
    primary_title = Column("primaryTitle", String)
    original_title = Column("originalTitle", String)
    is_adult = Column("isAdult", Integer)
    start_year = Column("startYear", Integer, nullable=True)
    end_year = Column("endYear", Integer, nullable=True)
    runtime_minutes = Column("runtimeMinutes", Integer, nullable=True)
    genres = Column(String)

    ratings = relationship("Rating", back_populates="title", uselist=False)
    crew = relationship("Crew", back_populates="title", uselist=False)
    principals = relationship("PrincipalCast", back_populates="title")