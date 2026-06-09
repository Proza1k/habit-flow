from datetime import date

from fastapi import APIRouter, Depends, Form, HTTPException, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.services import habit_service

router = APIRouter(prefix="/habits", tags=["habits"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def list_habits_page(request: Request, db: Session = Depends(get_db)):
    habits = habit_service.list_habits(db)
    metrics_by_id = {habit.id: habit_service.metrics_for_habit(habit) for habit in habits}
    return templates.TemplateResponse(
        "habits/list.html",
        {
            "request": request,
            "habits": habits,
            "metrics_by_id": metrics_by_id,
            "summary": habit_service.dashboard_summary(habits),
        },
    )


@router.get("/new")
def new_habit_page(request: Request):
    return templates.TemplateResponse(
        "habits/form.html",
        {
            "request": request,
            "habit": None,
            "action": "/habits",
            "title": "Новая привычка",
        },
    )


@router.post("")
def create_habit(
    title: str = Form(...),
    description: str = Form(""),
    category: str = Form("Личное"),
    frequency: str = Form("daily"),
    target_days: int = Form(30),
    accent_color: str = Form("#2f80ed"),
    db: Session = Depends(get_db),
):
    habit_service.create_habit(
        db=db,
        title=title,
        description=description,
        category=category,
        frequency=frequency,
        target_days=target_days,
        accent_color=accent_color,
    )
    return RedirectResponse(url="/habits/?created=1", status_code=303)


@router.get("/calendar")
def calendar_page(request: Request, db: Session = Depends(get_db)):
    habits = habit_service.list_habits(db)
    return templates.TemplateResponse(
        "habits/calendar.html",
        {
            "request": request,
            "habits": habits,
            "days": habit_service.calendar_days(habits),
        },
    )


@router.get("/statistics")
def statistics_page(request: Request, db: Session = Depends(get_db)):
    habits = habit_service.list_habits(db)
    metrics_by_id = {habit.id: habit_service.metrics_for_habit(habit) for habit in habits}
    return templates.TemplateResponse(
        "habits/statistics.html",
        {
            "request": request,
            "habits": habits,
            "metrics_by_id": metrics_by_id,
            "summary": habit_service.dashboard_summary(habits),
        },
    )


@router.get("/api")
def list_habits_api(db: Session = Depends(get_db)) -> list[dict[str, str | int | bool | None]]:
    habits = habit_service.list_habits(db)
    return [
        {
            "id": habit.id,
            "title": habit.title,
            "description": habit.description,
            "category": habit.category,
            "frequency": habit.frequency,
            "completed_today": habit_service.metrics_for_habit(habit).completed_today,
        }
        for habit in habits
    ]


@router.get("/{habit_id}")
def habit_detail(habit_id: int, request: Request, db: Session = Depends(get_db)):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")

    return templates.TemplateResponse(
        "habits/detail.html",
        {
            "request": request,
            "habit": habit,
            "metrics": habit_service.metrics_for_habit(habit),
            "completion_dates": habit_service.completion_dates(habit),
            "today": date.today(),
        },
    )


@router.get("/{habit_id}/edit")
def edit_habit_page(habit_id: int, request: Request, db: Session = Depends(get_db)):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")
    return templates.TemplateResponse(
        "habits/form.html",
        {
            "request": request,
            "habit": habit,
            "action": f"/habits/{habit.id}",
            "title": "Редактирование привычки",
        },
    )


@router.post("/{habit_id}")
def update_habit(
    habit_id: int,
    title: str = Form(...),
    description: str = Form(""),
    category: str = Form("Личное"),
    frequency: str = Form("daily"),
    target_days: int = Form(30),
    accent_color: str = Form("#2f80ed"),
    db: Session = Depends(get_db),
):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")
    habit_service.update_habit(db, habit, title, description, category, frequency, target_days, accent_color)
    return RedirectResponse(url=f"/habits/{habit.id}?updated=1", status_code=303)


@router.post("/{habit_id}/complete")
def complete_habit(habit_id: int, db: Session = Depends(get_db)):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")
    habit_service.mark_completed(db, habit)
    return RedirectResponse(url="/habits/?completed=1", status_code=303)


@router.post("/{habit_id}/uncomplete")
def uncomplete_habit(habit_id: int, db: Session = Depends(get_db)):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")
    habit_service.unmark_completed(db, habit)
    return RedirectResponse(url="/habits/?uncompleted=1", status_code=303)


@router.post("/{habit_id}/delete")
def delete_habit(habit_id: int, db: Session = Depends(get_db)):
    habit = habit_service.get_habit(db, habit_id)
    if habit is None:
        raise HTTPException(status_code=404, detail="Привычка не найдена")
    habit_service.archive_habit(db, habit)
    return RedirectResponse(url="/habits/?deleted=1", status_code=303)
