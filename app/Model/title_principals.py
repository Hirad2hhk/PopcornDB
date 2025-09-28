from sqlalchemy import Column, String, Integer, ForeignKey
from sqlalchemy.orm import relationship
from Config import Base

class PrincipalCast(Base):
    __tablename__ = "principal_cast"

    tconst = Column(String, ForeignKey("titles.tconst"), primary_key=True)
    ordering = Column(Integer, primary_key=True)
    nconst = Column(String, ForeignKey("people.nconst"))
    category = Column(String)  # actor, actress, director, etc.
    job = Column(String, nullable=True)
    characters = Column(String, nullable=True)

    title = relationship("Title", back_populates="principals")
    person = relationship("Person", back_populates="principals")