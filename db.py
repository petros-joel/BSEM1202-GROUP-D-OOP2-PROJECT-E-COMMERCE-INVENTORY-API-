from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Your PostgreSQL connection with password 160407
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://postgres:160407@localhost:5432/apexwear")

# Create async engine
engine = create_async_engine(
    DATABASE_URL, 
    echo=True,  # Shows SQL queries - helpful for debugging
    pool_size=10,  # Connection pool for production
    max_overflow=20
)

# Session factory
AsyncSessionLocal = async_sessionmaker(
    engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)

# Base class for models
Base = declarative_base()

# Dependency injection for database sessions
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()