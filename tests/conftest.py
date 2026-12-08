import asyncio
import os
from urllib.parse import quote_plus
import pytest

from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    AsyncSession
)
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import NullPool

from api.main import app
from api.database import Base, get_db
import api.models


TEST_DATABASE_URL = (
    f"mysql+aiomysql://{quote_plus(os.environ['DB_USER'])}:"
    f"{quote_plus(os.environ['DB_PASSWORD'])}"
    f"@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '3306')}/"
    f"{os.getenv('TEST_DB_NAME', 'recruitment_test')}?charset=utf8mb4"
)

test_engine = create_async_engine(
    TEST_DATABASE_URL,
    poolclass=NullPool
)

TestSessionLocal = sessionmaker(
    bind=test_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False
)


async def override_get_db():
    async with TestSessionLocal() as session:
        yield session


async def create_tables():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def drop_tables():
    async with test_engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.fixture
def client():
    asyncio.run(drop_tables())
    asyncio.run(create_tables())

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client

    finally:
        app.dependency_overrides.pop(get_db, None)
        asyncio.run(drop_tables())
        asyncio.run(test_engine.dispose())
