# Class Diagram HabitFlow

```mermaid
classDiagram
    class Habit {
        +int id
        +str title
        +str description
        +str frequency
        +datetime created_at
    }

    class HabitCompletion {
        +int id
        +int habit_id
        +date completion_date
        +datetime created_at
    }

    class HabitRepository {
        +get_all()
        +get_by_id()
        +create()
        +update()
        +delete()
    }

    class HabitService {
        +create_habit()
        +mark_completed()
        +get_history()
        +calculate_current_streak()
        +calculate_best_streak()
    }

    Habit "1" --> "0..*" HabitCompletion
    HabitRepository --> Habit
    HabitRepository --> HabitCompletion
    HabitService --> HabitRepository
```
