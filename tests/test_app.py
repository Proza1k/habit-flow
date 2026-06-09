from fastapi.testclient import TestClient

from app.database import SessionLocal
from app.main import app
from app.models.habit import Habit


client = TestClient(app)


def test_root_page_opens():
    response = client.get("/")

    assert response.status_code == 200
    assert "HabitFlow" in response.text


def test_habits_api_returns_list():
    response = client.get("/habits/api")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_habits_page_opens():
    response = client.get("/habits/")

    assert response.status_code == 200
    assert "Привычки" in response.text


def test_create_habit_from_form():
    title = "Тестовая привычка pytest"
    response = client.post(
        "/habits",
        data={
            "title": title,
            "description": "Создано автоматическим тестом",
            "category": "Учеба",
            "frequency": "daily",
            "target_days": 14,
            "accent_color": "#2f80ed",
        },
        follow_redirects=False,
    )

    assert response.status_code == 303

    with SessionLocal() as db:
        db.query(Habit).filter(Habit.title == title).delete()
        db.commit()
