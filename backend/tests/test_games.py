import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from backend.main import app, get_db
from backend.database import Base

SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test_gaming_vault.db"
engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def create_test_database():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_game_valid_data():
    response = client.post(
        "/games/",
        json={
            "name": "The Legend of Zelda",
            "platform": "Switch",
            "year": 2017,
            "genre": "Adventure",
            "publisher": "Nintendo",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "The Legend of Zelda"
    assert data["platform"] == "Switch"
    assert data["genre"] == "Adventure"
    assert data["publisher"] == "Nintendo"


def test_create_game_empty_name_fails():
    response = client.post(
        "/games/",
        json={"name": "", "platform": "PC", "year": 1985, "genre": "Platform", "publisher": "Nintendo"},
    )
    assert response.status_code == 422


def test_create_game_invalid_year_fails():
    response = client.post(
        "/games/",
        json={"name": "Metroid", "platform": "NES", "year": 1800, "genre": "Action", "publisher": "Nintendo"},
    )
    assert response.status_code == 422
