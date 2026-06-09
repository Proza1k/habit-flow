from fastapi import FastAPI
from fastapi.requests import Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import Base, SessionLocal, engine
from app.routes.habits import router as habits_router
from app.services.habit_service import dashboard_summary, list_habits, metrics_for_habit, seed_demo_data

Base.metadata.create_all(bind=engine)
templates = Jinja2Templates(directory="app/templates")

app = FastAPI(
    title="HabitFlow",
    description="Учебное веб-приложение для отслеживания привычек.",
    version="0.1.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
app.include_router(habits_router)

with SessionLocal() as db:
    seed_demo_data(db)


@app.get("/")
def read_root(request: Request):
    db: Session = SessionLocal()
    try:
        habits = list_habits(db)
        metrics_by_id = {habit.id: metrics_for_habit(habit) for habit in habits}
        summary = dashboard_summary(habits)
    finally:
        db.close()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "project_name": "HabitFlow",
            "habits": habits[:4],
            "metrics_by_id": metrics_by_id,
            "summary": summary,
        },
    )
