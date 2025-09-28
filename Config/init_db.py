from Config.database import Base, engine
from app.Model import *

print(Base.metadata.tables.keys())
print("Creating tables...")

Base.metadata.create_all(bind=engine)
print("Tables created!")