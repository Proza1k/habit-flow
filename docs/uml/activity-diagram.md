# Activity Diagram HabitFlow

```mermaid
flowchart TD
    Start([Начало])
    OpenApp[Пользователь открывает приложение]
    ShowHabits[Система показывает список привычек]
    HasHabit{Нужная привычка существует?}
    CreateHabit[Создать привычку]
    SelectHabit[Выбрать привычку]
    MarkDone[Отметить выполнение]
    CheckDuplicate{Отметка за дату уже есть?}
    ShowWarning[Показать сообщение]
    SaveCompletion[Сохранить выполнение]
    Recalculate[Пересчитать streak и статистику]
    ShowProgress[Показать обновленный прогресс]
    Finish([Конец])

    Start --> OpenApp --> ShowHabits --> HasHabit
    HasHabit -- Нет --> CreateHabit --> ShowHabits
    HasHabit -- Да --> SelectHabit --> MarkDone --> CheckDuplicate
    CheckDuplicate -- Да --> ShowWarning --> Finish
    CheckDuplicate -- Нет --> SaveCompletion --> Recalculate --> ShowProgress --> Finish
```
