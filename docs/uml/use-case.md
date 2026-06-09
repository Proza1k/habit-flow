# Use Case диаграмма HabitFlow

```mermaid
flowchart LR
    User["Пользователь"]
    ViewHabits["Просмотреть список привычек"]
    CreateHabit["Создать привычку"]
    EditHabit["Редактировать привычку"]
    DeleteHabit["Удалить привычку"]
    MarkDone["Отметить выполнение привычки"]
    ViewHistory["Просмотреть историю"]
    ViewCalendar["Просмотреть календарный прогресс"]
    ViewStats["Просмотреть статистику"]

    User --> ViewHabits
    User --> CreateHabit
    User --> EditHabit
    User --> DeleteHabit
    User --> MarkDone
    User --> ViewHistory
    User --> ViewCalendar
    User --> ViewStats
```
