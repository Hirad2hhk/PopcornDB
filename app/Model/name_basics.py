from sqlalchemy import Column, String, Integer
from sqlalchemy.orm import relationship
from Config import Base

class Person(Base):
    __tablename__ = "people"

    nconst = Column(String, primary_key=True)
    primary_name = Column("primaryName", String)
    birth_year = Column("birthYear", Integer, nullable=True)
    death_year = Column("deathYear", Integer, nullable=True)
    primary_profession = Column("primaryProfession", String)  # comma-separated
    known_for_titles = Column("knownForTitles", String)     # comma-separated

    principals = relationship("PrincipalCast", back_populates="person")