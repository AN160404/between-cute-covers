from sqlalchemy import create_engine
from app.config import settings

engine = create_engine(settings.DATABASE_URL)

try:
    with engine.connect() as conn:
        print("SUCCESS: Connected to database")
except Exception as e:
    print("ERROR:")
    print(e)