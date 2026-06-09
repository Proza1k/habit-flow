from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.habit import Habit, HabitCompletion


@dataclass(frozen=True)
class HabitMetrics:
    total_days: int
    completed_days: int
    missed_days: int
    completion_rate: int
    current_streak: int
    best_streak: int
    completed_today: bool


def list_habits(db: Session) -> list[Habit]:
    return db.query(Habit).filter(Habit.is_active.is_(True)).order_by(Habit.created_at.desc()).all()


def get_habit(db: Session, habit_id: int) -> Habit | None:
    return db.query(Habit).filter(Habit.id == habit_id).first()


def create_habit(
    db: Session,
    title: str,
    description: str | None,
    category: str,
    frequency: str,
    target_days: int,
    accent_color: str,
) -> Habit:
    habit = Habit(
        title=title.strip(),
        description=(description or "").strip() or None,
        category=category,
        frequency=frequency,
        target_days=target_days,
        accent_color=accent_color,
    )
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit


def update_habit(
    db: Session,
    habit: Habit,
    title: str,
    description: str | None,
    category: str,
    frequency: str,
    target_days: int,
    accent_color: str,
) -> Habit:
    habit.title = title.strip()
    habit.description = (description or "").strip() or None
    habit.category = category
    habit.frequency = frequency
    habit.target_days = target_days
    habit.accent_color = accent_color
    db.commit()
    db.refresh(habit)
    return habit


def archive_habit(db: Session, habit: Habit) -> None:
    habit.is_active = False
    db.commit()


def mark_completed(db: Session, habit: Habit, completion_date: date | None = None) -> bool:
    target_date = completion_date or date.today()
    completion = HabitCompletion(habit_id=habit.id, completion_date=target_date)
    db.add(completion)
    try:
        db.commit()
        return True
    except IntegrityError:
        db.rollback()
        return False


def unmark_completed(db: Session, habit: Habit, completion_date: date | None = None) -> bool:
    target_date = completion_date or date.today()
    completion = (
        db.query(HabitCompletion)
        .filter(
            HabitCompletion.habit_id == habit.id,
            HabitCompletion.completion_date == target_date,
        )
        .first()
    )
    if completion is None:
        return False

    db.delete(completion)
    db.commit()
    return True


def completion_dates(habit: Habit) -> set[date]:
    return {completion.completion_date for completion in habit.completions}


def calculate_current_streak(dates: set[date], today: date | None = None) -> int:
    if not dates:
        return 0

    current_day = today or date.today()
    if current_day not in dates and current_day - timedelta(days=1) in dates:
        current_day = current_day - timedelta(days=1)

    streak = 0
    while current_day in dates:
        streak += 1
        current_day -= timedelta(days=1)
    return streak


def calculate_best_streak(dates: set[date]) -> int:
    best = 0
    current = 0
    previous_day: date | None = None

    for day in sorted(dates):
        if previous_day is not None and day == previous_day + timedelta(days=1):
            current += 1
        else:
            current = 1
        best = max(best, current)
        previous_day = day

    return best


def metrics_for_habit(habit: Habit, today: date | None = None) -> HabitMetrics:
    current_day = today or date.today()
    dates = completion_dates(habit)
    start_day = habit.created_at.date()
    total_days = max((current_day - start_day).days + 1, 1)
    completed_days = len([day for day in dates if start_day <= day <= current_day])
    missed_days = max(total_days - completed_days, 0)
    completion_rate = round((completed_days / total_days) * 100)

    return HabitMetrics(
        total_days=total_days,
        completed_days=completed_days,
        missed_days=missed_days,
        completion_rate=completion_rate,
        current_streak=calculate_current_streak(dates, current_day),
        best_streak=calculate_best_streak(dates),
        completed_today=current_day in dates,
    )


def calendar_days(habits: list[Habit], days: int = 35) -> list[dict[str, object]]:
    today = date.today()
    all_dates = {habit.id: completion_dates(habit) for habit in habits}
    result = []

    for offset in range(days - 1, -1, -1):
        current_day = today - timedelta(days=offset)
        completed_count = sum(1 for habit in habits if current_day in all_dates[habit.id])
        result.append(
            {
                "date": current_day,
                "label": current_day.strftime("%d.%m"),
                "weekday": current_day.strftime("%a"),
                "completed_count": completed_count,
                "total_count": len(habits),
                "intensity": 0 if not habits else round((completed_count / len(habits)) * 100),
            }
        )

    return result


def dashboard_summary(habits: list[Habit]) -> dict[str, int]:
    metrics = [metrics_for_habit(habit) for habit in habits]
    completed_today = sum(1 for item in metrics if item.completed_today)
    average_rate = round(sum(item.completion_rate for item in metrics) / len(metrics)) if metrics else 0
    best_streak = max((item.best_streak for item in metrics), default=0)

    return {
        "habits_count": len(habits),
        "completed_today": completed_today,
        "average_rate": average_rate,
        "best_streak": best_streak,
    }


def seed_demo_data(db: Session) -> None:
    if db.query(Habit).count() > 0:
        return

    demo_habits = [
        {
            "title": "Читать 20 минут",
            "description": "Профессиональная литература и учебные материалы.",
            "category": "Учеба",
            "frequency": "daily",
            "target_days": 30,
            "accent_color": "#2f80ed",
            "days": [0, 1, 2, 4, 5, 6, 7, 8, 10, 11, 12],
        },
        {
            "title": "Утренняя зарядка",
            "description": "Короткая разминка для энергии на день.",
            "category": "Здоровье",
            "frequency": "daily",
            "target_days": 21,
            "accent_color": "#10b981",
            "days": [0, 1, 3, 4, 5, 8, 9],
        },
        {
            "title": "Практика Python",
            "description": "Решить одну задачу или изучить один прием разработки.",
            "category": "Развитие",
            "frequency": "daily",
            "target_days": 45,
            "accent_color": "#f59e0b",
            "days": [0, 1, 2, 3, 4, 5, 6],
        },
    ]

    today = date.today()
    for item in demo_habits:
        habit = create_habit(
            db=db,
            title=item["title"],
            description=item["description"],
            category=item["category"],
            frequency=item["frequency"],
            target_days=item["target_days"],
            accent_color=item["accent_color"],
        )
        for days_ago in item["days"]:
            db.add(HabitCompletion(habit_id=habit.id, completion_date=today - timedelta(days=days_ago)))
    db.commit()
