from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from Config import Base

class Rating(Base):
    __tablename__ = "ratings"

    title_id= Column(String, ForeignKey("titles.tconst"), primary_key=True)
    average_rating = Column("average_rating", Float)
    num_votes = Column("num_votes", Integer)

    title = relationship("Title", back_populates="ratings")