from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship

from Config import Base
class Crew(Base):
    __tablename__ = "crews"

    tconst = Column(String, ForeignKey("titles.tconst"), primary_key=True)
    directors = Column(String)  # comma-separated person IDs
    writers = Column(String)    # comma-separated person IDs

    title = relationship("Title", back_populates="crew")