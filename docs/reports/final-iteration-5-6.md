# Итоговая итерация 5/6. Моделирование данных, демонстрация прототипа и сквозная трассировка требований

## Содержание

- [1. Цель итоговой итерации](#1-цель-итоговой-итерации)
- [2. План работ](#2-план-работ)
- [3. Краткое описание проекта](#3-краткое-описание-проекта)
- [4. Итоги предыдущих итераций](#4-итоги-предыдущих-итераций)
- [5. Концепция итогового решения](#5-концепция-итогового-решения)
- [6. Модель предметной области](#6-модель-предметной-области)
- [7. Domain Model Diagram](#7-domain-model-diagram)
- [8. Логическая модель данных](#8-логическая-модель-данных)
- [9. ER Diagram](#9-er-diagram)
- [10. Связь модели данных с требованиями](#10-связь-модели-данных-с-требованиями)
- [11. Ключевые сценарии использования](#11-ключевые-сценарии-использования)
- [12. Ошибочные сценарии](#12-ошибочные-сценарии)
- [13. Сценарии развития системы](#13-сценарии-развития-системы)
- [14. Демонстрация прототипа](#14-демонстрация-прототипа)
- [15. Prototype Demonstration Script](#15-prototype-demonstration-script)
- [16. Обработка данных внешних систем](#16-обработка-данных-внешних-систем)
- [17. Сквозная трассировка требований](#17-сквозная-трассировка-требований)
- [18. Трассировка бизнес-целей к функциональным требованиям](#18-трассировка-бизнес-целей-к-функциональным-требованиям)
- [19. Трассировка требований заинтересованных лиц к сценариям](#19-трассировка-требований-заинтересованных-лиц-к-сценариям)
- [20. Трассировка атрибутов качества к архитектурным решениям](#20-трассировка-атрибутов-качества-к-архитектурным-решениям)
- [21. Трассировка данных](#21-трассировка-данных)
- [22. Архитектурная связность решения](#22-архитектурная-связность-решения)
- [23. Итоговый MVP](#23-итоговый-mvp)
- [24. Критерии готовности итогового выпуска](#24-критерии-готовности-итогового-выпуска)
- [25. Риски и ограничения итогового решения](#25-риски-и-ограничения-итогового-решения)
- [26. Выводы по проекту](#26-выводы-по-проекту)
- [27. Направления дальнейшего развития](#27-направления-дальнейшего-развития)
- [28. Итоговая презентация](#28-итоговая-презентация)
- [Project overview](#project-overview)
- [Semester roadmap](#semester-roadmap)
- [Problem and value](#problem-and-value)
- [Stakeholders](#stakeholders)
- [Business goals](#business-goals)
- [MVP](#mvp)
- [Solution concept](#solution-concept)
- [Logical architecture](#logical-architecture)
- [Domain model](#domain-model)
- [Data model](#data-model)
- [Key scenarios](#key-scenarios)
- [Prototype demonstration](#prototype-demonstration)
- [External systems](#external-systems)
- [Requirements traceability](#requirements-traceability)
- [Data traceability](#data-traceability)
- [Quality attributes and architecture](#quality-attributes-and-architecture)
- [Results achieved](#results-achieved)
- [Limitations](#limitations)
- [Future development](#future-development)
- [Lessons learned](#lessons-learned)
- [Final conclusion](#final-conclusion)
- [29. Repository release structure](#29-repository-release-structure)
- [30. Final README Update](#30-final-readme-update)
- [Статус проекта](#статус-проекта)
- [Реализованные функции прототипа](#реализованные-функции-прототипа)
- [Документация](#документация)
- [Запуск прототипа](#запуск-прототипа)
- [Итоговые результаты](#итоговые-результаты)

## Методическая рамка документа

Данный итоговый отчет объединяет результаты проекта и показывает сквозную связность решения: от бизнес-целей и требований до модели данных, сценариев, архитектуры, прототипа и финальной демонстрации.

Документ оформлен в академическом стиле: сначала задается цель итерации, затем описываются выполненные аналитические или проектные работы, после чего фиксируются выводы, ограничения и дальнейшие шаги. Такая структура позволяет проследить развитие проекта от идеи к реализованному MVP.

---


## 1. Цель итоговой итерации

Цель итоговой итерации 5/6 - показать целостность и жизнеспособность решения HabitFlow через связь бизнес-целей, требований, логической архитектуры, модели данных, пользовательских сценариев и прототипа.

На предыдущих этапах были последовательно сформированы идея проекта, бизнес-контекст, требования и логическая архитектура. В итоговой итерации эти результаты объединяются в единую картину: какие цели решает система, какие функции входят в MVP, какие данные необходимы для работы, какие компоненты участвуют в сценариях и каким образом прототип подтверждает реализуемость выбранного решения.

Итоговый документ фиксирует завершенное состояние учебного проекта и может использоваться для финальной защиты, демонстрации прототипа и планирования дальнейшего развития.

## 2. План работ

В рамках итоговой итерации были запланированы следующие работы:

- уточнение модели предметной области;
- построение модели данных;
- описание ключевых сценариев использования;
- описание ошибочных сценариев;
- описание сценариев развития системы;
- демонстрация прототипа;
- трассировка требований;
- подготовка финальной презентации;
- формирование итогового выпуска проекта.

## 3. Краткое описание проекта

HabitFlow - веб-приложение для отслеживания привычек. Идея проекта заключается в том, чтобы помочь пользователю формировать регулярные полезные действия через ежедневные отметки, визуализацию прогресса, streak-серии и статистику.

Целевые пользователи:

- студенты, которым нужно поддерживать учебные привычки;
- пользователи, работающие над самодисциплиной;
- люди, отслеживающие спорт, здоровье, чтение или саморазвитие;
- преподаватели и проверяющие, оценивающие учебный проект.

Проблема пользователя состоит в том, что без фиксации прогресса полезные привычки легко забываются, пропуски не анализируются, а мотивация снижается. HabitFlow решает эту проблему за счет простого веб-интерфейса и понятной обратной связи.

Ценность системы:

- помогает видеть ежедневный прогресс;
- поддерживает мотивацию через streak;
- показывает статистику и календарь активности;
- снижает сложность ведения привычек вручную;
- служит учебным примером полного цикла анализа и проектирования.

Границы MVP:

- создание и просмотр привычек;
- ежедневная отметка выполнения;
- расчет базового streak;
- календарный прогресс;
- простая статистика;
- базовая структура веб-приложения и документации.

## 4. Итоги предыдущих итераций

| Iteration | Main Focus | Main Results | Artifacts |
| --- | --- | --- | --- |
| Итерация 1 | Организация проекта | Сформирована команда, выбрана тема, создан репозиторий, подготовлен README | `README.md`, `docs/reports/iteration-1.md`, `docs/presentations/iteration-1.md` |
| Итерация 2 | Бизнес-анализ и предметная область | Проведен анализ конкурентов, stakeholders, границ системы, внешних систем и бизнес-процессов | `docs/reports/iteration-2.md`, `docs/presentations/iteration-2.md` |
| Итерация 3 | Требования и MVP | Сформированы бизнес-требования, пользовательские требования, функциональные требования, атрибуты качества и MVP | `docs/reports/iteration-3.md`, `docs/presentations/iteration-3.md` |
| Итерация 4 | Концепция решения и логическая архитектура | Описаны C4 context, container diagram, компоненты, потоки данных и архитектурные решения | `docs/reports/iteration-4.md`, `docs/presentations/iteration-4.md` |

## 5. Концепция итогового решения

Итоговое решение HabitFlow представляет собой модульное веб-приложение для персонального отслеживания привычек. Пользователь работает с системой через веб-интерфейс: создает привычки, отмечает выполнение, просматривает календарь прогресса, анализирует статистику и отслеживает streak-серии.

Система обрабатывает следующие данные:

- данные пользователя;
- данные привычек;
- категории привычек;
- цели привычек;
- отметки выполнения;
- статистические показатели;
- напоминания;
- календарные события;
- статусы уведомлений.

Потенциальные внешние системы:

- Email Service для email-уведомлений;
- Push Notification Service для push-напоминаний;
- Calendar Service для синхронизации с календарем;
- OAuth Provider для внешней авторизации.

Решение жизнеспособно как MVP, потому что оно фокусируется на основном пользовательском сценарии: создать привычку, отметить выполнение, увидеть прогресс и сделать выводы. Дополнительные возможности, такие как интеграции, расширенная аналитика и мобильное приложение, не блокируют ценность MVP и могут быть реализованы позже.

## 6. Модель предметной области

### User

- Meaning: пользователь системы, который создает и отслеживает привычки.
- Responsibility: владеет привычками, отметками, напоминаниями и прогрессом.
- Key attributes: идентификатор, имя, email, статус, дата создания.
- Relation to other concepts: связан с Habit, Reminder, Notification, CalendarEvent.

### Habit

- Meaning: регулярное действие, которое пользователь хочет выполнять.
- Responsibility: хранит описание отслеживаемой активности.
- Key attributes: идентификатор, название, описание, статус, периодичность, дата создания.
- Relation to other concepts: принадлежит User, может относиться к HabitCategory, иметь HabitGoal, HabitCompletion, Streak, Statistic и Reminder.

### HabitCategory

- Meaning: группа привычек по смыслу или сфере жизни.
- Responsibility: помогает организовывать привычки.
- Key attributes: идентификатор, название, описание, цвет или визуальная метка.
- Relation to other concepts: одна категория может объединять несколько Habit.

### HabitGoal

- Meaning: цель, связанная с привычкой.
- Responsibility: задает ожидаемый результат или периодичность выполнения.
- Key attributes: идентификатор, описание цели, целевое значение, период.
- Relation to other concepts: связана с Habit и используется при анализе прогресса.

### HabitCompletion

- Meaning: факт выполнения привычки за конкретную дату.
- Responsibility: фиксирует ежедневный прогресс.
- Key attributes: идентификатор, дата выполнения, дата создания.
- Relation to other concepts: принадлежит Habit, используется для Streak и Statistic.

### Streak

- Meaning: серия непрерывного выполнения привычки.
- Responsibility: показывает мотивационный показатель регулярности.
- Key attributes: текущая серия, лучшая серия, дата начала, дата окончания.
- Relation to other concepts: рассчитывается на основе HabitCompletion.

### Statistic

- Meaning: агрегированная информация о выполнении привычек.
- Responsibility: помогает пользователю анализировать прогресс.
- Key attributes: период, количество выполнений, количество пропусков, процент выполнения.
- Relation to other concepts: строится на основе Habit и HabitCompletion.

### Reminder

- Meaning: настройка напоминания о привычке.
- Responsibility: определяет, когда и как пользователь должен получить напоминание.
- Key attributes: канал, время, периодичность, статус.
- Relation to other concepts: связана с User и Habit, порождает Notification.

### CalendarEvent

- Meaning: календарное представление привычки или выполнения.
- Responsibility: связывает привычку с календарным отображением или внешней синхронизацией.
- Key attributes: дата события, статус синхронизации, внешний идентификатор.
- Relation to other concepts: связано с Habit и Calendar Service.

### Notification

- Meaning: сообщение пользователю о привычке или событии.
- Responsibility: фиксирует факт подготовки или отправки уведомления.
- Key attributes: канал, текст, дата отправки, статус доставки.
- Relation to other concepts: создается на основе Reminder и может относиться к Habit.

## 7. Domain Model Diagram

```mermaid
classDiagram
    class User {
        +id
        +имя
        +email
        +статус
        +датаСоздания
    }

    class Habit {
        +id
        +название
        +описание
        +периодичность
        +статус
        +датаСоздания
    }

    class HabitCategory {
        +id
        +название
        +описание
        +цвет
    }

    class HabitGoal {
        +id
        +описаниеЦели
        +целевоеЗначение
        +период
    }

    class HabitCompletion {
        +id
        +датаВыполнения
        +датаСоздания
    }

    class Streak {
        +текущаяСерия
        +лучшаяСерия
        +датаНачала
        +датаОкончания
    }

    class Statistic {
        +период
        +количествоВыполнений
        +количествоПропусков
        +процентВыполнения
    }

    class Reminder {
        +id
        +канал
        +время
        +периодичность
        +статус
    }

    class CalendarEvent {
        +id
        +датаСобытия
        +статусСинхронизации
        +внешнийИдентификатор
    }

    class Notification {
        +id
        +канал
        +текст
        +датаОтправки
        +статусДоставки
    }

    User "1" --> "0..*" Habit : создает
    HabitCategory "1" --> "0..*" Habit : группирует
    Habit "1" --> "0..1" HabitGoal : имеет
    Habit "1" --> "0..*" HabitCompletion : содержит
    HabitCompletion "0..*" --> "1" Streak : используется_для
    HabitCompletion "0..*" --> "1" Statistic : используется_для
    Habit "1" --> "0..*" Reminder : имеет
    Reminder "1" --> "0..*" Notification : порождает
    Habit "1" --> "0..*" CalendarEvent : отображается
```

## 8. Логическая модель данных

| Entity name | Purpose | Fields | Field type | Constraints | Relationships |
| --- | --- | --- | --- | --- | --- |
| users | Хранение пользователей | id, name, email, status, created_at | integer, string, string, string, datetime | id уникален, email уникален, name обязателен | Один пользователь имеет много habits и reminders |
| habits | Хранение привычек | id, user_id, category_id, title, description, frequency, status, created_at, updated_at | integer, integer, integer, string, text, string, string, datetime, datetime | title обязателен, user_id обязателен | Принадлежит users, может принадлежать habit_categories, имеет completions |
| habit_categories | Группировка привычек | id, user_id, name, description, color | integer, integer, string, text, string | name обязателен | Принадлежит users, связана с habits |
| habit_completions | Хранение ежедневных отметок | id, habit_id, completion_date, created_at | integer, integer, date, datetime | одна отметка на привычку и дату | Принадлежит habits |
| reminders | Настройки напоминаний | id, user_id, habit_id, channel, reminder_time, frequency, status | integer, integer, integer, string, time, string, string | user_id и habit_id обязательны | Связаны с users и habits |
| statistics | Агрегированные показатели | id, user_id, habit_id, period_start, period_end, completed_count, missed_count, completion_rate | integer, integer, integer, date, date, integer, integer, decimal | период обязателен | Рассчитываются по habits и habit_completions |

## 9. ER Diagram

```mermaid
erDiagram
    users ||--o{ habits : owns
    users ||--o{ habit_categories : creates
    users ||--o{ reminders : configures
    users ||--o{ statistics : views

    habit_categories ||--o{ habits : groups
    habits ||--o{ habit_completions : has
    habits ||--o{ reminders : reminds
    habits ||--o{ statistics : produces

    users {
        int id PK
        string name
        string email
        string status
        datetime created_at
    }

    habit_categories {
        int id PK
        int user_id FK
        string name
        string description
        string color
    }

    habits {
        int id PK
        int user_id FK
        int category_id FK
        string title
        string description
        string frequency
        string status
        datetime created_at
        datetime updated_at
    }

    habit_completions {
        int id PK
        int habit_id FK
        date completion_date
        datetime created_at
    }

    reminders {
        int id PK
        int user_id FK
        int habit_id FK
        string channel
        time reminder_time
        string frequency
        string status
    }

    statistics {
        int id PK
        int user_id FK
        int habit_id FK
        date period_start
        date period_end
        int completed_count
        int missed_count
        decimal completion_rate
    }
```

## 10. Связь модели данных с требованиями

| Data Entity | Related Requirement | Related Scenario | Used By Component |
| --- | --- | --- | --- |
| users | UR-001, FR-001 | User registration | Auth Component |
| users | UR-002, FR-002 | User login | Auth Component |
| users | FR-004 | Access own habits | User Profile Component |
| habits | UR-003, FR-006 | Create habit | Habit Management Component |
| habits | UR-004, FR-009 | View habit list | Habit Management Component |
| habits | UR-006, FR-011 | Edit habit | Habit Management Component |
| habits | UR-007, FR-013 | Delete habit | Habit Management Component |
| habit_categories | UR-004 | Organize habits | Habit Management Component |
| habit_completions | UR-008, FR-016 | Mark habit completed | Daily Tracking Component |
| habit_completions | FR-018 | Prevent duplicate completion | Daily Tracking Component |
| habit_completions | UR-010, FR-019 | Cancel completion | Daily Tracking Component |
| habit_completions | UR-013, FR-028 | View calendar | Calendar Component |
| statistics | UR-014, FR-029 | View statistics | Statistics Component |
| statistics | FR-027 | Analyze period | Statistics Component |
| reminders | FR-031 | Configure reminder | Notification Component |
| reminders | FR-033 | Send reminder | Notification Component |
| users | QA-011 | Data isolation | Auth Component |
| habits | BR-013 | Track different habits | Habit Management Component |

## 11. Ключевые сценарии использования

### 11.1 User registration

- Goal: создать пользовательскую учетную запись.
- Actor: пользователь.
- Preconditions: пользователь еще не зарегистрирован.
- Main flow:
  1. Пользователь открывает форму регистрации.
  2. Пользователь вводит имя и email.
  3. Система проверяет корректность данных.
  4. Система создает пользователя.
  5. Пользователь получает доступ к личному пространству.
- Involved data entities: users.
- Involved components: Auth Component, User Profile Component.
- Result: создан пользователь, готовый работать с привычками.

### 11.2 User login

- Goal: войти в систему и получить доступ к личным привычкам.
- Actor: пользователь.
- Preconditions: пользователь зарегистрирован.
- Main flow:
  1. Пользователь открывает форму входа.
  2. Пользователь вводит учетные данные.
  3. Система проверяет пользователя.
  4. Система открывает личный список привычек.
- Involved data entities: users.
- Involved components: Auth Component.
- Result: пользователь вошел в систему.

### 11.3 Create habit

- Goal: добавить новую привычку.
- Actor: пользователь.
- Preconditions: пользователь находится в системе.
- Main flow:
  1. Пользователь открывает форму создания привычки.
  2. Вводит название, описание и периодичность.
  3. Система проверяет обязательные данные.
  4. Система сохраняет привычку.
  5. Система показывает обновленный список.
- Involved data entities: habits, habit_categories.
- Involved components: Habit Management Component.
- Result: привычка создана и доступна для отслеживания.

### 11.4 Edit habit

- Goal: изменить данные привычки.
- Actor: пользователь.
- Preconditions: привычка существует.
- Main flow:
  1. Пользователь открывает детали привычки.
  2. Выбирает редактирование.
  3. Изменяет название, описание или периодичность.
  4. Система сохраняет изменения.
- Involved data entities: habits, habit_categories.
- Involved components: Habit Management Component.
- Result: данные привычки обновлены.

### 11.5 Delete habit

- Goal: удалить или деактивировать неактуальную привычку.
- Actor: пользователь.
- Preconditions: привычка существует.
- Main flow:
  1. Пользователь выбирает привычку.
  2. Нажимает удаление.
  3. Система запрашивает подтверждение.
  4. Система удаляет или скрывает привычку.
- Involved data entities: habits, habit_completions, reminders.
- Involved components: Habit Management Component.
- Result: привычка больше не отображается как активная.

### 11.6 Mark habit completed

- Goal: зафиксировать выполнение привычки за день.
- Actor: пользователь.
- Preconditions: привычка активна.
- Main flow:
  1. Пользователь открывает список привычек.
  2. Нажимает отметку выполнения.
  3. Система проверяет, нет ли отметки за эту дату.
  4. Система сохраняет отметку.
  5. Система обновляет streak и прогресс.
- Involved data entities: habits, habit_completions, statistics.
- Involved components: Daily Tracking Component, Streak Calculation Component, Statistics Component.
- Result: выполнение за день зафиксировано.

### 11.7 View habit calendar

- Goal: увидеть выполнение привычек в календарном виде.
- Actor: пользователь.
- Preconditions: есть привычки и отметки выполнения.
- Main flow:
  1. Пользователь открывает календарь.
  2. Система получает отметки за период.
  3. Система отображает выполненные и пропущенные дни.
- Involved data entities: habits, habit_completions.
- Involved components: Calendar Component, Daily Tracking Component.
- Result: пользователь видит календарный прогресс.

### 11.8 View statistics

- Goal: проанализировать прогресс.
- Actor: пользователь.
- Preconditions: есть данные о привычках и отметках.
- Main flow:
  1. Пользователь открывает статистику.
  2. Система получает данные за период.
  3. Система рассчитывает показатели.
  4. Пользователь видит статистику.
- Involved data entities: habits, habit_completions, statistics.
- Involved components: Statistics Component, Streak Calculation Component.
- Result: пользователь получает аналитическую информацию.

### 11.9 Configure reminder

- Goal: настроить напоминание о привычке.
- Actor: пользователь.
- Preconditions: привычка существует.
- Main flow:
  1. Пользователь открывает настройки привычки.
  2. Выбирает канал и время напоминания.
  3. Система проверяет корректность времени.
  4. Система сохраняет напоминание.
- Involved data entities: reminders, habits, users.
- Involved components: Notification Component.
- Result: напоминание настроено.

### 11.10 Export or view progress report

- Goal: получить отчет о прогрессе.
- Actor: пользователь.
- Preconditions: есть данные за период.
- Main flow:
  1. Пользователь открывает отчет.
  2. Выбирает период.
  3. Система формирует показатели и сводку.
  4. Пользователь просматривает результат.
- Involved data entities: habits, habit_completions, statistics.
- Involved components: Statistics Component, Reporting Component.
- Result: пользователь получает отчет о прогрессе.

## 12. Ошибочные сценарии

| Error scenario | Cause | System reaction | User message | Related component | Related data |
| --- | --- | --- | --- | --- | --- |
| Invalid login | Неверные учетные данные | Система отклоняет вход | Неверный email или пароль | Auth Component | users |
| Duplicate habit name | У пользователя уже есть привычка с таким названием | Система предлагает изменить название | Привычка с таким названием уже существует | Habit Management Component | habits |
| Completion already exists | Отметка за выбранную дату уже сохранена | Система не создает повторную запись | Привычка уже отмечена за эту дату | Daily Tracking Component | habit_completions |
| Notification service unavailable | Внешний сервис недоступен | Система сохраняет статус ошибки | Напоминание временно не отправлено | Notification Component | reminders, notifications |
| Invalid reminder time | Пользователь указал некорректное время | Система не сохраняет настройку | Укажите корректное время напоминания | Notification Component | reminders |
| Statistics cannot be calculated | Нет привычек или отметок за период | Система показывает пустое состояние | Недостаточно данных для статистики | Statistics Component | statistics, habit_completions |

## 13. Сценарии развития системы

| Scenario | Value | Required architecture changes | Affected data model elements | Risks |
| --- | --- | --- | --- | --- |
| Mobile application | Доступ с телефона и рост регулярности | Выделение стабильного API, адаптация UX | users, habits, habit_completions | Увеличение объема разработки |
| Google Calendar integration | Связь привычек с календарем | Calendar Adapter, OAuth permissions | habits, CalendarEvent | Ошибки синхронизации |
| Push notifications | Повышение удержания пользователей | Notification Adapter, очередь уведомлений | reminders, Notification | Недоставка уведомлений |
| AI habit recommendations | Персональные советы | Аналитический модуль, модель рекомендаций | habits, statistics | Сложность и риск нерелевантных советов |
| Team habits | Совместные привычки | Модель групп, роли, совместный доступ | users, habits, completions | Усложнение прав доступа |
| Advanced analytics | Глубокий анализ поведения | Расширение Statistics Component | statistics, habit_completions | Производительность расчетов |
| Cloud synchronization | Работа с разных устройств | Внешнее хранилище, синхронизация состояния | users, habits, completions | Конфликты данных |

## 14. Демонстрация прототипа

В рамках итоговой доработки прототип был расширен до рабочего демонстрационного MVP. Приложение теперь содержит не только API-заготовку, но и полноценный веб-интерфейс на Jinja2: главную страницу, список привычек, форму создания и редактирования, ежедневную отметку, календарный прогресс и страницу статистики. Для первого запуска добавлены демонстрационные данные, позволяющие сразу показать сценарии без ручной подготовки базы.

| Prototype function | Purpose | User action | System response | Data used | Related requirement |
| --- | --- | --- | --- | --- | --- |
| Habit list page | Показать текущие привычки | Открыть список привычек | Система отображает привычки | habits | FR-009 |
| Habit creation form | Создать новую привычку | Заполнить и отправить форму | Система добавляет привычку | habits, habit_categories | FR-006 |
| Daily completion mark | Зафиксировать выполнение | Нажать отметку выполнения | Система сохраняет отметку | habit_completions | FR-016 |
| Progress calendar | Показать прогресс по датам | Открыть календарь | Система отображает дни выполнения | habit_completions | FR-028 |
| Basic streak calculation | Показать серию выполнения | Просмотреть привычку или статистику | Система показывает текущий streak | habit_completions, statistics | FR-023 |
| Simple statistics page | Проанализировать прогресс | Открыть статистику | Система показывает показатели | statistics, habits | FR-029 |

## 15. Prototype Demonstration Script

1. Open application: открыть HabitFlow в браузере и показать главную страницу.
2. View main page: объяснить назначение системы и основные разделы.
3. Create new habit: создать привычку, например "Читать 20 минут".
4. Mark habit as completed: отметить созданную привычку выполненной за текущий день.
5. View streak: показать, что система учитывает серию выполнения.
6. View calendar: открыть календарное представление и показать день выполнения.
7. View statistics: открыть статистику и объяснить основные показатели.
8. Explain data model: показать, какие сущности участвуют в сценарии: User, Habit, HabitCompletion, Statistic.
9. Explain architecture components: связать сценарий с Habit Management, Daily Tracking, Streak Calculation и Statistics.
10. Explain requirement traceability: показать, как бизнес-цель связана с требованием, сценарием, данными и функцией прототипа.

## 16. Обработка данных внешних систем

| External System | Scenario | Data Sent | Data Received | Format | Sync/Async | Prototype Status |
| --- | --- | --- | --- | --- | --- | --- |
| Email Service | Email-напоминание о привычке | Email, текст, время отправки | Статус доставки | JSON или SMTP | Async | Концептуально описано, не обязательно реализовано |
| Push Notification Service | Push-уведомление | Идентификатор устройства, сообщение | Статус доставки | JSON | Async | Отложено за пределы MVP |
| Calendar Service | Синхронизация привычек | Название привычки, дата, периодичность | Календарное событие, статус | JSON | Sync/Async | Концептуально описано |
| OAuth Provider | Внешний вход | Запрос авторизации | Профиль пользователя, статус входа | JSON / OAuth claims | Sync | Может быть заменено упрощенным входом |

## 17. Сквозная трассировка требований

| Business Goal | Business Requirement | Stakeholder Need | User Requirement | Functional Requirement | Scenario | Data Entity | Component | Prototype Function |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Повысить регулярность выполнения | BR-001 | Ежедневно фиксировать прогресс | UR-008 | FR-016 | Mark habit completed | habit_completions | Daily Tracking | Daily completion mark |
| Упростить старт | BR-002 | Быстро создать привычку | UR-001 | FR-006 | Create habit | habits | Habit Management | Habit creation form |
| Сделать прогресс видимым | BR-003 | Видеть историю выполнения | UR-013 | FR-028 | View habit calendar | habit_completions | Calendar | Progress calendar |
| Поддержать мотивацию | BR-004 | Видеть текущую серию | UR-011 | FR-023 | View streak | habit_completions | Streak Calculation | Basic streak calculation |
| Дать аналитику | BR-005 | Видеть статистику | UR-014 | FR-029 | View statistics | statistics | Statistics | Simple statistics page |
| Улучшить понятность | BR-006 | Использовать без инструкции | UR-020 | FR-015 | Any main scenario | habits | User Interface | Main page and feedback |
| Подготовить защиту | BR-007 | Видеть документацию | UR-022 | FR-036 | Explain traceability | all entities | Reporting | Documentation demo |
| Ограничить MVP | BR-008 | Реализовать главное | UR-001, UR-008 | FR-006, FR-016 | Create and complete habit | habits, completions | Habit + Tracking | Core prototype |
| Обеспечить развитие | BR-009 | Расширять систему | UR-021 | FR-031 | Configure reminder | reminders | Notification | Reminder concept |
| Поддержать ежедневный сценарий | BR-010 | Быстро отмечать день | UR-009 | FR-017 | Mark habit completed | habit_completions | Daily Tracking | Completion status |
| Дать обратную связь | BR-011 | Понимать результат действия | UR-017 | FR-015 | Create habit | habits | UI / Habit Management | Success message |
| Показать пропуски | BR-012 | Анализировать дни | UR-016 | FR-026 | View statistics | statistics | Statistics | Statistics page |
| Поддержать разные привычки | BR-013 | Создавать разные цели | UR-003 | FR-007 | Create habit | habits | Habit Management | Habit creation form |
| Напоминать о привычках | BR-014 | Не забывать выполнение | UR-017 | FR-031 | Configure reminder | reminders | Notification | Reminder concept |
| Сформировать позиционирование | BR-015 | Презентовать ценность | UR-022 | FR-036 | Final demo | all entities | Reporting | Final documentation |

## 18. Трассировка бизнес-целей к функциональным требованиям

| Business Goal | KPI | Functional Requirements | How Prototype Supports It |
| --- | --- | --- | --- |
| Повысить регулярность выполнения привычек | Доля выполненных дней | FR-016, FR-017, FR-020 | Прототип позволяет отмечать выполнение и хранить историю |
| Упростить старт использования | Время создания первой привычки | FR-006, FR-014, FR-015 | Форма создания привычки демонстрирует быстрый старт |
| Сделать прогресс наглядным | Наличие календаря | FR-028 | Календарь показывает выполненные дни |
| Поддержать мотивацию | Наличие streak | FR-023, FR-024 | Прототип показывает серию выполнения |
| Дать базовую аналитику | Наличие статистики | FR-025, FR-027, FR-029 | Страница статистики показывает показатели |
| Поддержать учебную защиту | Полнота документации | FR-036 | Документация связывает требования, архитектуру и прототип |

## 19. Трассировка требований заинтересованных лиц к сценариям

| Stakeholder | Need | Requirement | Use Case Scenario | Prototype Demonstration |
| --- | --- | --- | --- | --- |
| User | Создавать привычки | UR-001, FR-006 | Create habit | Habit creation form |
| User | Отмечать выполнение | UR-008, FR-016 | Mark habit completed | Daily completion mark |
| User | Видеть прогресс | UR-013, FR-028 | View habit calendar | Progress calendar |
| User | Анализировать статистику | UR-014, FR-029 | View statistics | Simple statistics page |
| Product Owner | Ограничить MVP | BR-008 | Core scenario | MVP demo |
| Development Team | Иметь понятные компоненты | QA-015 | Explain architecture | Architecture explanation |
| Administrator | Поддерживать систему | UR-021 | Admin overview | Conceptual admin scope |
| University Supervisor | Оценить трассируемость | UR-022, FR-036 | Explain traceability | Final documentation |

## 20. Трассировка атрибутов качества к архитектурным решениям

| Quality Attribute | Requirement | Architectural Decision | Component | Explanation |
| --- | --- | --- | --- | --- |
| Availability | Система доступна для демонстрации | MVP не зависит от внешних сервисов | Core components | Базовые функции работают без интеграций |
| Reliability | Отметки не теряются | Единый Daily Tracking Component | Daily Tracking | Все отметки проходят через один сценарий |
| Performance | Быстрый ежедневный сценарий | Модульный монолит для MVP | Backend API, Services | Нет сетевой сложности между сервисами |
| Scalability | Возможность развития | Слоистая архитектура | Application Layer | Модули можно развивать отдельно |
| Extensibility | Новые интеграции | Adapter pattern | Integration Component | Внешние сервисы подключаются через адаптеры |
| Security | Доступ только к своим данным | Auth Component | Auth, User Profile | Пользовательские данные логически изолированы |
| Usability | Простота без инструкции | Web UI + Bootstrap | Presentation Layer | Интерфейс ориентирован на простые действия |
| Maintainability | Изменения локализованы | Component model | All components | Ответственность разделена по компонентам |

## 21. Трассировка данных

| Data Entity | Scenario | Component | Operation | Requirement |
| --- | --- | --- | --- | --- |
| users | User registration | Auth Component | Create | FR-001 |
| users | User login | Auth Component | Read / Validate | FR-002 |
| habits | Create habit | Habit Management | Create | FR-006 |
| habits | Edit habit | Habit Management | Update | FR-011 |
| habits | Delete habit | Habit Management | Delete / Deactivate | FR-013 |
| habit_categories | Create habit | Habit Management | Read / Assign | FR-007 |
| habit_completions | Mark habit completed | Daily Tracking | Create | FR-016 |
| habit_completions | Duplicate completion check | Daily Tracking | Validate | FR-018 |
| habit_completions | View calendar | Calendar Component | Read | FR-028 |
| statistics | View statistics | Statistics Component | Calculate / Read | FR-029 |
| statistics | View progress report | Reporting Component | Aggregate | FR-034 |
| reminders | Configure reminder | Notification Component | Create / Update | FR-031 |
| reminders | Invalid reminder time | Notification Component | Validate | FR-033 |
| users | External OAuth login | Auth Component | Match / Create | FR-002 |
| habits | Calendar synchronization | Calendar Component | Read / Export | FR-028 |

## 22. Архитектурная связность решения

Требования напрямую влияют на архитектуру HabitFlow. Потребность пользователя в создании привычек формирует Habit Management Component, ежедневные отметки требуют Daily Tracking Component, а желание видеть прогресс приводит к появлению Streak Calculation, Calendar и Statistics.

Модель данных поддерживает сценарии за счет сущностей User, Habit и HabitCompletion. Эти сущности образуют основу MVP: пользователь владеет привычками, привычки имеют ежедневные отметки, а отметки используются для календаря, streak и статистики.

Сценарии подтверждают MVP, потому что каждый ключевой пользовательский путь связан с конкретным набором требований и данных. Если пользователь может создать привычку, отметить выполнение и увидеть прогресс, значит базовая ценность продукта уже демонстрируется.

Прототип показывает жизнеспособность решения через минимальный end-to-end путь: от открытия приложения до просмотра статистики. Это подтверждает, что концепция не остается только документацией, а может быть выражена в рабочем учебном продукте.

Атрибуты качества поддерживаются архитектурой через модульность, разделение ответственности, отсутствие обязательной зависимости от внешних сервисов в MVP и возможность будущего расширения через адаптеры.

## 23. Итоговый MVP

### Included in MVP

- главная страница приложения;
- список привычек;
- создание привычки;
- ежедневная отметка выполнения;
- базовый расчет streak;
- календарный прогресс;
- простая статистика;
- базовая документация и диаграммы.

### Excluded from MVP

- полноценная внешняя авторизация;
- реальные push-уведомления;
- реальная интеграция с Google Calendar;
- мобильное приложение;
- командные привычки;
- AI-рекомендации;
- production deployment;
- расширенная аналитика.

### MVP value

MVP демонстрирует главную ценность HabitFlow: пользователь может начать отслеживать привычку и увидеть результат своих действий в виде отметок, streak и статистики.

### MVP limitations

- упрощенный интерфейс;
- ограниченная статистика;
- внешние интеграции описаны концептуально;
- нет промышленной модели безопасности;
- нет масштабного нагрузочного тестирования.

### Release criteria

- ключевые сценарии описаны и связаны с требованиями;
- модель данных поддерживает MVP;
- прототип демонстрирует основные функции;
- документация завершена;
- презентация подготовлена;
- репозиторий структурирован.

## 24. Критерии готовности итогового выпуска

Definition of Done для итогового выпуска:

- документация по всем итерациям подготовлена;
- диаграммы Mermaid добавлены в документацию;
- рабочий веб-прототип запускается локально;
- реальные скриншоты приложения сохранены в `docs/assets/screenshots/`;
- PPTX-презентации подготовлены в `docs/presentations/`;
- модель предметной области описана;
- логическая модель данных описана;
- ключевые сценарии использования описаны;
- ошибочные сценарии описаны;
- прототип демонстрирует ключевые сценарии;
- сквозная трассировка требований выполнена;
- финальная презентация подготовлена;
- структура репозитория организована;
- README отражает состояние проекта;
- дальнейшие направления развития определены.

## 25. Риски и ограничения итогового решения

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Limited time | Часть функций может остаться концептуальной | Сохранять фокус на MVP |
| Simplified prototype | Прототип может не покрывать все будущие сценарии | Четко отделять MVP от roadmap |
| Incomplete external integrations | Уведомления и календарь могут быть только описаны | Использовать концептуальные адаптеры и mock-подход |
| No production deployment | Нельзя оценить промышленную эксплуатацию | Указать как направление развития |
| Limited scalability testing | Не проверена работа на больших данных | Зафиксировать нагрузочные предположения |
| Possible requirement gaps | Некоторые ожидания могут быть не описаны | Использовать трассировку и ревью требований |
| Overcomplication | Избыточная архитектура может мешать реализации | Держать модульный монолит для MVP |
| Weak security model in MVP | Ограниченная защита пользовательских данных | Планировать доработку аутентификации |

## 26. Выводы по проекту

В ходе проекта HabitFlow была выполнена последовательная работа от идеи до итоговой концепции решения. Команда сформировала тему, провела анализ конкурентов, описала заинтересованных лиц, бизнес-процессы, требования, MVP, логическую архитектуру, модель данных и сценарии.

Было достигнуто:

- сформирована продуктовая идея;
- определены пользователи и их потребности;
- описаны требования разных уровней;
- создана логическая архитектура;
- подготовлена модель предметной области;
- описана логическая модель данных;
- выполнена сквозная трассировка;
- подготовлен сценарий демонстрации прототипа.

В процессе работы были изучены методы бизнес-анализа, системного анализа и архитектурного проектирования: stakeholder analysis, CJM, JTBD, Event Storming, C4 model, traceability matrix, MoSCoW, quality attributes и ADR.

Концепция системы развивалась от простой идеи трекера привычек до структурированного решения с компонентами, данными, сценариями и требованиями. Решение является согласованным, потому что каждая ключевая функция связана с пользовательской потребностью, бизнес-целью, данными и архитектурным компонентом.

Улучшить проект можно за счет расширения прототипа, внедрения реальной авторизации, интеграции уведомлений, улучшения статистики и подготовки production deployment.

## 27. Направления дальнейшего развития

Возможные направления развития HabitFlow:

- production deployment;
- улучшение пользовательской аутентификации;
- email- и push-уведомления;
- синхронизация с календарем;
- мобильная версия;
- расширенная аналитика;
- AI-рекомендации привычек;
- социальные и командные привычки;
- экспорт отчетов;
- персональные цели и достижения;
- настройка категорий и фильтров;
- улучшение UX/UI.

## 28. Итоговая презентация

Итоговая презентация подготовлена в двух форматах:

- Markdown-структура ниже используется как содержательная основа;
- готовый PowerPoint-файл находится по пути `docs/presentations/final-iteration-5-6.pptx`.

# HabitFlow. Итоговая итерация 5/6

---

## Project overview

- HabitFlow - веб-приложение для отслеживания привычек
- Пользователь создает привычки и отмечает выполнение
- Система показывает прогресс, streak и статистику
- Цель - поддержка самодисциплины

---

## Semester roadmap

- Итерация 1: команда, тема, репозиторий
- Итерация 2: бизнес-анализ и предметная область
- Итерация 3: требования и MVP
- Итерация 4: концепция решения и архитектура
- Итерация 5/6: модель данных, прототип, трассировка

---

## Problem and value

- Проблема: привычки легко забываются без фиксации
- Пользователь не видит стабильность выполнения
- HabitFlow делает прогресс наглядным
- Streak и статистика поддерживают мотивацию

---

## Stakeholders

- Пользователь
- Product Owner
- Команда разработки
- Администратор
- Преподаватель / руководитель проекта

---

## Business goals

- Повысить регулярность выполнения привычек
- Упростить старт использования
- Сделать прогресс наглядным
- Поддержать ежедневный сценарий
- Подготовить проект к защите

---

## MVP

В MVP включено:

- список привычек
- создание привычки
- ежедневная отметка
- streak
- календарный прогресс
- простая статистика

---

## Solution concept

- Веб-приложение
- Модульная логическая структура
- Основной сценарий: создать, отметить, увидеть прогресс
- Внешние интеграции вынесены за пределы ядра MVP

---

## Logical architecture

- Presentation Layer
- API Layer
- Application Layer
- Domain Layer
- Infrastructure Layer
- Data Layer

---

## Domain model

Ключевые понятия:

- User
- Habit
- HabitCategory
- HabitGoal
- HabitCompletion
- Streak
- Statistic
- Reminder
- Notification

---

## Data model

Основные сущности:

- users
- habits
- habit_categories
- habit_completions
- reminders
- statistics

---

## Key scenarios

- Регистрация
- Вход
- Создание привычки
- Редактирование привычки
- Удаление привычки
- Отметка выполнения
- Календарь
- Статистика

---

## Prototype demonstration

Сценарий демонстрации:

1. Открыть приложение
2. Создать привычку
3. Отметить выполнение
4. Показать streak
5. Показать календарь
6. Показать статистику

---

## External systems

- Email Service
- Push Notification Service
- Calendar Service
- OAuth Provider

В MVP интеграции могут быть концептуальными.

---

## Requirements traceability

Связаны:

- бизнес-цели
- бизнес-требования
- потребности stakeholders
- пользовательские требования
- функциональные требования
- сценарии
- данные
- компоненты

---

## Data traceability

Данные поддерживают сценарии:

- users для регистрации и входа
- habits для управления привычками
- habit_completions для выполнения
- statistics для аналитики
- reminders для уведомлений

---

## Quality attributes and architecture

- Availability: MVP не зависит от внешних сервисов
- Reliability: единый Daily Tracking
- Performance: простой модульный монолит
- Extensibility: адаптеры интеграций
- Usability: простой веб-интерфейс

---

## Results achieved

- Подготовлена документация
- Описаны требования
- Построена архитектура
- Описана модель данных
- Сформирована трассировка
- Подготовлен сценарий демонстрации

---

## Limitations

- Упрощенный прототип
- Нет production deployment
- Внешние интеграции не реализованы полностью
- Ограниченная статистика
- Упрощенная безопасность MVP

---

## Future development

- Production deployment
- Улучшенная авторизация
- Уведомления
- Calendar sync
- Mobile version
- Advanced analytics
- AI recommendations
- Team habits

---

## Lessons learned

- Бизнес-анализ
- Требования
- MVP
- C4 model
- Модель данных
- Трассировка требований
- Архитектурное мышление

---

## Final conclusion

HabitFlow прошел путь от идеи до согласованной концепции решения. Итоговый MVP показывает базовую ценность продукта и создает основу для дальнейшего развития.

## 29. Repository release structure

```text
habitflow/
├── app/
│   ├── models/
│   ├── routes/
│   ├── schemas/
│   ├── services/
│   ├── templates/
│   └── static/
├── docs/
│   ├── reports/
│   ├── presentations/
│   ├── uml/
│   ├── architecture/
│   └── requirements/
├── tests/
├── README.md
├── requirements.txt
└── .gitignore
```

Назначение папок:

- `app/` - исходные материалы прототипа веб-приложения;
- `app/models/` - модели предметной области и данных на уровне приложения;
- `app/routes/` - маршруты веб-приложения и API;
- `app/schemas/` - структуры входных и выходных данных;
- `app/services/` - прикладные сценарии и бизнес-логика;
- `app/templates/` - HTML-шаблоны;
- `app/static/` - статические файлы интерфейса;
- `docs/reports/` - отчеты по итерациям;
- `docs/presentations/` - презентации по итерациям;
- `docs/uml/` - UML- и Mermaid-диаграммы;
- `docs/architecture/` - архитектурные материалы, C4, ADR;
- `docs/requirements/` - требования, трассировка, backlog;
- `tests/` - тесты прототипа;
- `README.md` - основное описание проекта;
- `requirements.txt` - зависимости Python-проекта;
- `.gitignore` - исключения для Git.

## 30. Final README Update

Рекомендуемый финальный раздел для README:

```markdown
## Статус проекта

HabitFlow находится в состоянии учебного MVP. Подготовлены аналитические, архитектурные и проектные материалы, PPTX-презентации, скриншоты и рабочий прототип веб-приложения для демонстрации ключевых сценариев.

## Реализованные функции прототипа

- главная страница приложения;
- список привычек;
- создание и редактирование привычек;
- ежедневная отметка выполнения;
- расчет streak;
- календарный прогресс;
- страница статистики.

## Документация

Основные материалы находятся в папке `docs/`:

- отчеты по итерациям: `docs/reports/`;
- Markdown- и PPTX-презентации: `docs/presentations/`;
- скриншоты приложения: `docs/assets/screenshots/`;
- UML и Mermaid-диаграммы: `docs/uml/`;
- архитектурные материалы: `docs/architecture/`;
- требования и трассировка: `docs/requirements/`.

## Запуск прототипа

```bash
python3 -m pip install -r requirements.txt
uvicorn app.main:app --reload
```

После запуска приложение доступно по адресу:

```text
http://127.0.0.1:8000
```

## Итоговые результаты

В проекте подготовлена полная учебная документация: бизнес-анализ, требования, MVP, логическая архитектура, модель данных, ключевые сценарии, риски и сквозная трассировка требований. HabitFlow готов к демонстрации как учебный проект и может развиваться в полноценное веб-приложение для отслеживания привычек.
```
