from __future__ import annotations

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
PRESENTATIONS = ROOT / "docs" / "presentations"
ASSETS = ROOT / "docs" / "assets" / "screenshots"

BLUE = RGBColor(37, 99, 235)
GREEN = RGBColor(16, 185, 129)
DARK = RGBColor(22, 32, 51)
MUTED = RGBColor(100, 116, 139)
LIGHT = RGBColor(244, 247, 251)
WHITE = RGBColor(255, 255, 255)


def font(size: int = 24, bold: bool = False, color: RGBColor = DARK):
    return {"size": Pt(size), "bold": bold, "color": color}


def wrapped(text: str, width: int) -> str:
    if not text:
        return ""
    lines = []
    for raw_line in str(text).splitlines():
        if not raw_line.strip():
            lines.append("")
            continue
        lines.extend(textwrap.wrap(raw_line, width=width, break_long_words=False, replace_whitespace=False))
    return "\n".join(lines)


def configure_frame(frame, margin=0.05):
    frame.word_wrap = True
    frame.auto_size = MSO_AUTO_SIZE.TEXT_TO_FIT_SHAPE
    frame.margin_left = Inches(margin)
    frame.margin_right = Inches(margin)
    frame.margin_top = Inches(margin)
    frame.margin_bottom = Inches(margin)


def add_text(slide, text, x, y, w, h, size=24, bold=False, color=DARK, align=None, max_chars=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    configure_frame(frame)
    paragraph = frame.paragraphs[0]
    if align:
        paragraph.alignment = align
    run = paragraph.add_run()
    line_width = max_chars or max(12, int(w * 9.5))
    run.text = wrapped(text, line_width)
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return box


def add_bullets(slide, items, x, y, w, h, size=18, color=DARK):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    configure_frame(frame)
    line_width = max(18, int(w * 10.5))
    for index, item in enumerate(items):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        item_lines = textwrap.wrap(item, width=line_width, break_long_words=False)
        paragraph.text = "• " + ("\n  ".join(item_lines) if item_lines else item)
        paragraph.level = 0
        paragraph.font.size = Pt(size)
        paragraph.font.color.rgb = color
        paragraph.space_after = Pt(6)
    return box


def add_card(slide, x, y, w, h, title, body="", accent=BLUE):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RGBColor(219, 227, 239)
    shape.shadow.inherit = False
    add_text(slide, title, x + 0.18, y + 0.16, w - 0.36, 0.42, 15, True, accent, max_chars=max(12, int(w * 8)))
    if body:
        add_text(slide, body, x + 0.18, y + 0.66, w - 0.36, h - 0.82, 11, False, MUTED, max_chars=max(16, int(w * 9)))
    return shape


def add_header(slide, title, subtitle=None):
    add_text(slide, title, 0.55, 0.35, 9.1, 0.55, 25, True, max_chars=55)
    if subtitle:
        add_text(slide, subtitle, 0.58, 0.92, 8.8, 0.35, 12, False, MUTED, max_chars=80)
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.58), Inches(1.25), Inches(2.1), Inches(0.04))
    line.fill.solid()
    line.fill.fore_color.rgb = BLUE
    line.line.color.rgb = BLUE


def blank_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = RGBColor(15, 23, 42)
    add_text(slide, "HabitFlow", 0.75, 0.55, 2.5, 0.4, 18, True, GREEN)
    add_text(slide, title, 0.75, 2.0, 8.4, 1.65, 36, True, WHITE, max_chars=28)
    add_text(slide, subtitle, 0.78, 3.85, 6.6, 0.95, 16, False, RGBColor(203, 213, 225), max_chars=48)
    add_card(slide, 9.2, 1.55, 3.1, 3.9, "MVP", "Привычки · отметки · streak · календарь · статистика", GREEN)
    return slide


def add_image_slide(prs, title, subtitle, image_path, caption):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, title, subtitle)
    slide.shapes.add_picture(str(image_path), Inches(0.65), Inches(1.55), width=Inches(8.2))
    add_card(slide, 9.2, 1.55, 3.4, 2.2, "Что видно", caption, GREEN)
    return slide


def make_diagram_assets():
    ASSETS.mkdir(parents=True, exist_ok=True)
    try:
        title_font = ImageFont.truetype("Arial.ttf", 34)
        font_regular = ImageFont.truetype("Arial.ttf", 22)
        font_small = ImageFont.truetype("Arial.ttf", 18)
    except OSError:
        title_font = ImageFont.load_default()
        font_regular = ImageFont.load_default()
        font_small = ImageFont.load_default()

    arch = Image.new("RGB", (1600, 900), "#f4f7fb")
    d = ImageDraw.Draw(arch)
    d.text((70, 55), "Логическая архитектура HabitFlow", fill="#162033", font=title_font)
    layers = [
        ("Presentation Layer", "Jinja2 + Bootstrap: страницы, формы, dashboard"),
        ("API Layer", "FastAPI: маршруты и HTTP-взаимодействие"),
        ("Application Layer", "Сервисы сценариев: привычки, отметки, статистика"),
        ("Domain Layer", "User, Habit, HabitCompletion, Streak, Statistic"),
        ("Data Layer", "SQLite + SQLAlchemy: хранение привычек и отметок"),
    ]
    y = 145
    colors = ["#dbeafe", "#ccfbf1", "#fef3c7", "#ede9fe", "#e2e8f0"]
    for i, (name, desc) in enumerate(layers):
        d.rounded_rectangle((105, y, 1495, y + 105), radius=18, fill=colors[i], outline="#cbd5e1", width=3)
        d.text((145, y + 20), name, fill="#1e293b", font=font_regular)
        d.text((520, y + 24), desc, fill="#475569", font=font_small)
        if i < len(layers) - 1:
            d.line((800, y + 105, 800, y + 138), fill="#2563eb", width=5)
        y += 138
    arch.save(ASSETS / "architecture-diagram.png")

    trace = Image.new("RGB", (1600, 900), "#ffffff")
    d = ImageDraw.Draw(trace)
    d.text((70, 55), "Сквозная трассировка требований", fill="#162033", font=title_font)
    nodes = [
        ("Бизнес-цель", 90, 250, "#dbeafe"),
        ("Бизнес-требование", 360, 250, "#ccfbf1"),
        ("User Story", 650, 250, "#fef3c7"),
        ("Сценарий", 900, 250, "#ede9fe"),
        ("Данные", 1130, 250, "#fee2e2"),
        ("Компонент", 1340, 250, "#e2e8f0"),
    ]
    for text, x, y, color in nodes:
        d.rounded_rectangle((x, y, x + 185, y + 110), radius=18, fill=color, outline="#cbd5e1", width=3)
        d.text((x + 22, y + 38), text, fill="#162033", font=font_small)
    for i in range(len(nodes) - 1):
        x = nodes[i][1] + 185
        y = nodes[i][2] + 55
        d.line((x + 10, y, nodes[i + 1][1] - 12, y), fill="#2563eb", width=5)
    d.text((130, 470), "Пример: повысить регулярность -> отмечать выполнение -> Mark habit completed -> habit_completions -> Daily Tracking", fill="#475569", font=font_regular)
    trace.save(ASSETS / "traceability-diagram.png")


def build_iteration_deck(filename: str, title: str, subtitle: str, slides: list[tuple[str, list[str]]]):
    prs = blank_deck()
    add_title_slide(prs, title, subtitle)
    for slide_title, bullets in slides:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        add_header(slide, slide_title)
        add_bullets(slide, bullets, 0.85, 1.65, 7.0, 4.8, 20)
        add_card(slide, 9.1, 1.65, 3.25, 3.6, "HabitFlow", "Учебный проект: от идеи и анализа к архитектуре, прототипу и защите.", BLUE)
    prs.save(PRESENTATIONS / filename)


def build_final_deck():
    prs = blank_deck()
    add_title_slide(
        prs,
        "Финальная защита проекта",
        "Трекер привычек: требования, архитектура, модель данных и рабочий MVP",
    )

    project = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(project, "Project overview", "HabitFlow как учебный продукт и рабочий MVP")
    add_bullets(
        project,
        [
            "Веб-приложение для отслеживания привычек.",
            "Пользователь создает привычки, отмечает выполнение и видит прогресс.",
            "Система поддерживает streak, календарь и базовую статистику.",
            "Проект показывает полный цикл: анализ -> требования -> архитектура -> прототип.",
        ],
        0.9,
        1.55,
        7.5,
        4.8,
        21,
    )
    add_card(project, 9.2, 1.55, 3.1, 3.0, "Ценность", "Пользователь видит дисциплину не как ощущение, а как измеримый прогресс.", GREEN)

    overview = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(overview, "Семестровая дорожная карта", "Проект развивался через аналитику, требования, архитектуру и прототип")
    steps = [
        ("1", "Идея и репозиторий"),
        ("2", "Бизнес-анализ"),
        ("3", "Требования и MVP"),
        ("4", "Логическая архитектура"),
        ("5/6", "Модель данных и прототип"),
    ]
    for idx, (num, label) in enumerate(steps):
        x = 0.75 + idx * 2.45
        add_card(overview, x, 2.0, 2.0, 1.8, f"Итерация {num}", label, BLUE if idx < 4 else GREEN)
    add_bullets(overview, ["Результат: рабочий интерфейс, документы и трассировка."], 0.9, 5.25, 11.3, 0.8, 20)

    problem = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(problem, "Problem and value", "Почему пользователю нужен HabitFlow")
    add_bullets(
        problem,
        [
            "Полезные привычки забываются без регулярной фиксации.",
            "Пользователь не видит долгосрочную динамику выполнения.",
            "После пропусков мотивация падает, потому что прогресс не очевиден.",
            "HabitFlow показывает отметки, streak и статистику.",
        ],
        0.9,
        1.55,
        8.0,
        4.8,
        22,
    )
    add_card(problem, 9.35, 1.7, 2.8, 2.6, "UVP", "Простой веб-трекер, который превращает дисциплину в видимый прогресс.", BLUE)

    stakeholders = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(stakeholders, "Stakeholders", "Кто влияет на требования и результат")
    for i, item in enumerate(["Пользователь", "Product Owner", "Команда разработки", "Администратор", "Преподаватель"]):
        add_card(stakeholders, 0.85 + (i % 3) * 4.1, 1.7 + (i // 3) * 2.1, 3.2, 1.45, item, "Потребности учтены в требованиях и сценариях", BLUE if i < 2 else GREEN)

    goals = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(goals, "Business goals", "Измеримые цели продукта")
    add_bullets(
        goals,
        [
            "Повысить регулярность выполнения привычек.",
            "Сократить время создания первой привычки.",
            "Сделать прогресс наглядным через календарь и статистику.",
            "Поддержать ежедневный сценарий отметки.",
            "Подготовить проект к защите как целостную систему.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        22,
    )
    add_card(goals, 9.65, 1.75, 2.3, 2.2, "KPI", "Completion rate · time to first habit · traceability coverage", GREEN)

    mvp = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(mvp, "MVP", "Минимальная версия без перегруза")
    for i, item in enumerate(["Список привычек", "Создание", "Отметка дня", "Streak", "Календарь", "Статистика"]):
        add_card(mvp, 0.85 + (i % 3) * 4.05, 1.55 + (i // 3) * 2.0, 3.2, 1.45, item, "Входит в демонстрационный прототип", GREEN)

    concept = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(concept, "Solution concept", "Модульное веб-приложение")
    add_bullets(
        concept,
        [
            "Формат веб-приложения выбран для простого доступа и демонстрации.",
            "Модульный монолит подходит для учебного MVP и ограниченной команды.",
            "Компоненты разделены по ответственности.",
            "Интеграции вынесены в адаптеры и не блокируют базовый сценарий.",
        ],
        0.9,
        1.55,
        8.5,
        4.8,
        21,
    )
    add_card(concept, 9.55, 1.7, 2.5, 2.7, "Почему это работает", "Простая архитектура закрывает MVP и оставляет путь к росту.", BLUE)

    add_image_slide(prs, "Главная страница прототипа", "Dashboard показывает ценность продукта за первые секунды", ASSETS / "home.png", "Сразу видны активные привычки, процент выполнения и лучший streak.")
    add_image_slide(prs, "Работа с привычками", "Пользовательский сценарий MVP: создать, отметить, открыть детали", ASSETS / "habits.png", "Карточки привычек показывают категорию, прогресс, streak и действие на сегодня.")
    add_image_slide(prs, "Календарный прогресс", "Heatmap делает регулярность визуальной", ASSETS / "calendar.png", "Пользователь видит, в какие дни привычки выполнялись чаще всего.")
    add_image_slide(prs, "Статистика", "Аналитика связывает отметки с выводами пользователя", ASSETS / "statistics.png", "Таблица показывает выполненные и пропущенные дни, streak и процент выполнения.")

    arch = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(arch, "Logical architecture", "Модульный монолит без лишнего усложнения")
    arch.shapes.add_picture(str(ASSETS / "architecture-diagram.png"), Inches(0.7), Inches(1.45), width=Inches(11.9))

    model = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(model, "Domain model", "Ключевые понятия предметной области")
    for x, title, body in [
        (0.8, "User", "Владеет привычками и прогрессом"),
        (3.4, "Habit", "Название, категория, цель, статус"),
        (6.0, "HabitCompletion", "Ежедневные отметки выполнения"),
        (8.9, "Statistic", "Streak, процент, выполненные дни"),
    ]:
        add_card(model, x, 1.8, 2.2, 2.0, title, body, GREEN)
    add_bullets(model, ["Ключевая связка MVP: User -> Habit -> HabitCompletion -> Statistic.", "Эта модель поддерживает календарь, streak и отчетность."], 1.0, 4.75, 10.8, 1.2, 20)

    data = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(data, "Data model", "Логические сущности MVP")
    for i, item in enumerate(["users", "habits", "habit_categories", "habit_completions", "reminders", "statistics"]):
        add_card(data, 0.9 + (i % 3) * 4.05, 1.55 + (i // 3) * 2.0, 3.15, 1.45, item, "Поддерживает сценарии и трассировку", BLUE if i in [0, 1, 3] else GREEN)

    scenarios = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(scenarios, "Key scenarios", "Основные пользовательские пути")
    add_bullets(
        scenarios,
        [
            "Регистрация и вход пользователя.",
            "Создание, редактирование и удаление привычки.",
            "Ежедневная отметка выполнения.",
            "Просмотр календаря и статистики.",
            "Настройка напоминаний как развитие продукта.",
        ],
        0.9,
        1.55,
        8.2,
        4.8,
        22,
    )
    add_card(scenarios, 9.35, 1.65, 2.9, 2.8, "Core flow", "Создать привычку -> отметить день -> увидеть прогресс", GREEN)

    prototype = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(prototype, "Prototype demonstration", "Что показываем на защите")
    add_bullets(
        prototype,
        [
            "Открыть главную страницу.",
            "Показать список привычек.",
            "Создать привычку через форму.",
            "Отметить выполнение за день.",
            "Открыть календарь и статистику.",
            "Связать сценарий с моделью данных и компонентами.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        21,
    )
    add_card(prototype, 9.55, 1.65, 2.55, 2.7, "Доказательство", "Скриншоты в deck сделаны с локального приложения.", BLUE)

    external = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(external, "External systems", "Интеграции как расширение, не зависимость MVP")
    for i, item in enumerate(["Email Service", "Push Notification Service", "Calendar Service", "OAuth Provider"]):
        add_card(external, 0.9 + (i % 2) * 5.55, 1.65 + (i // 2) * 2.0, 4.65, 1.45, item, "Концептуальный адаптер для будущей версии", BLUE)

    trace = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(trace, "Requirements traceability", "Цель, требование, сценарий, данные и компонент связаны в одну линию")
    trace.shapes.add_picture(str(ASSETS / "traceability-diagram.png"), Inches(0.7), Inches(1.45), width=Inches(11.9))

    data_trace = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(data_trace, "Data traceability", "Как сущности участвуют в сценариях")
    add_bullets(
        data_trace,
        [
            "users: регистрация, вход, изоляция данных.",
            "habits: создание, редактирование, список и детали.",
            "habit_completions: ежедневная отметка, календарь, streak.",
            "statistics: прогресс, отчетность, аналитика.",
            "reminders: будущие уведомления и удержание пользователя.",
        ],
        0.9,
        1.55,
        8.5,
        4.8,
        22,
    )
    add_card(data_trace, 9.55, 1.65, 2.55, 2.7, "Вывод", "Модель данных покрывает ключевые сценарии MVP.", GREEN)

    quality = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(quality, "Quality attributes and architecture")
    add_bullets(
        quality,
        [
            "Usability: основные действия доступны с главной навигации.",
            "Reliability: повторная отметка за день контролируется на уровне данных.",
            "Maintainability: маршруты, модели, сервисы и шаблоны разделены.",
            "Extensibility: уведомления и календарь вынесены как будущие адаптеры.",
        ],
        0.9,
        1.65,
        7.8,
        4.8,
        21,
    )
    add_card(quality, 9.25, 1.65, 3.0, 3.4, "Итог", "MVP не перегружен, но уже демонстрирует полный пользовательский цикл.", GREEN)

    results = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(results, "Results achieved", "Что готово к финальной сдаче")
    add_bullets(
        results,
        [
            "Рабочий FastAPI-прототип с Jinja2-интерфейсом.",
            "SQLite-модель привычек и отметок выполнения.",
            "Документация по итерациям 1-4 и итоговой итерации 5/6.",
            "Скриншоты приложения и диаграммные материалы.",
            "PPTX-презентации для защиты.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        22,
    )
    add_card(results, 9.45, 1.65, 2.75, 2.7, "Статус", "Готово к демонстрации как учебный MVP.", GREEN)

    limitations = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(limitations, "Limitations", "Что честно остается за пределами MVP")
    add_bullets(
        limitations,
        [
            "Нет production deployment.",
            "Аутентификация упрощена и требует развития.",
            "Внешние интеграции описаны концептуально.",
            "Статистика базовая, без продвинутой аналитики.",
            "Нагрузочное тестирование ограничено учебным масштабом.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        22,
    )
    add_card(limitations, 9.45, 1.65, 2.75, 2.7, "Почему это нормально", "Ограничения соответствуют границам учебного MVP.", BLUE)

    future = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(future, "Future development", "Куда развивать HabitFlow после защиты")
    add_bullets(
        future,
        [
            "Production deployment и мониторинг.",
            "Улучшенная авторизация.",
            "Email и push-уведомления.",
            "Синхронизация с календарем.",
            "Мобильная версия.",
            "AI-рекомендации и командные привычки.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        22,
    )
    add_card(future, 9.45, 1.65, 2.75, 2.7, "Roadmap", "Рост без пересборки ядра за счет компонентной структуры.", GREEN)

    lessons = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(lessons, "Lessons learned", "Компетенции, которые демонстрирует проект")
    add_bullets(
        lessons,
        [
            "Бизнес-анализ и stakeholder analysis.",
            "Формирование требований и MVP.",
            "C4-моделирование и ADR.",
            "Доменная и логическая модель данных.",
            "Сквозная трассировка требований.",
            "Демонстрация прототипа как доказательство решения.",
        ],
        0.9,
        1.55,
        8.4,
        4.8,
        22,
    )
    add_card(lessons, 9.45, 1.65, 2.75, 2.7, "Главный навык", "Связывать анализ, архитектуру и реализацию.", BLUE)

    final = prs.slides.add_slide(prs.slide_layouts[6])
    bg = final.background.fill
    bg.solid()
    bg.fore_color.rgb = RGBColor(15, 23, 42)
    add_text(final, "Финальный вывод", 0.85, 0.85, 7.5, 0.6, 30, True, WHITE)
    add_text(final, "HabitFlow прошел путь от идеи до работающего учебного MVP с документацией, архитектурой, моделью данных, трассировкой и презентационными материалами.", 0.9, 2.1, 8.2, 1.6, 25, False, RGBColor(226, 232, 240))
    add_card(final, 9.6, 1.65, 2.7, 2.8, "Готово к защите", "Прототип + отчеты + PPTX + скриншоты", GREEN)

    prs.save(PRESENTATIONS / "final-iteration-5-6.pptx")


def main():
    PRESENTATIONS.mkdir(parents=True, exist_ok=True)
    make_diagram_assets()

    build_iteration_deck(
        "iteration-1.pptx",
        "Итерация 1",
        "Команда, выбор темы и старт репозитория",
        [
            ("Цель", ["Сформировать команду", "Выбрать тему HabitFlow", "Создать репозиторий", "Подготовить первичный README"]),
            ("Результаты", ["Описана идея проекта", "Определены роли", "Создана структура документации", "Подготовлена презентация итерации"]),
            ("Следующий шаг", ["Перейти к анализу предметной области", "Изучить конкурентов", "Определить границы системы"]),
        ],
    )
    build_iteration_deck(
        "iteration-2.pptx",
        "Итерация 2",
        "Формализация проекта и анализ предметной области",
        [
            ("Бизнес-анализ", ["Изучены Habitica, Loop, Streaks, Productive, Everyday", "Определены stakeholders", "Описаны бизнес-процессы"]),
            ("Границы системы", ["Входит: привычки, отметки, прогресс, статистика", "Не входит: мобильное приложение, социальная механика, сложные интеграции"]),
            ("Результат", ["Подготовлены CJM, JTBD, Event Storming", "Сформирована база для требований"]),
        ],
    )
    build_iteration_deck(
        "iteration-3.pptx",
        "Итерация 3",
        "Формирование требований к системе",
        [
            ("Требования", ["Бизнес-требования", "Пользовательские требования", "User Stories", "Use Cases"]),
            ("MVP", ["Создание привычек", "Ежедневные отметки", "Streak", "Календарь", "Статистика"]),
            ("Трассируемость", ["Цели связаны с требованиями", "Требования связаны со сценариями", "MVP ограничен MoSCoW"]),
        ],
    )
    build_iteration_deck(
        "iteration-4.pptx",
        "Итерация 4",
        "Концепция решения и логическая архитектура",
        [
            ("Архитектура", ["C4 Context", "Container Diagram", "Component Model", "Data Flows"]),
            ("Решения", ["Веб-приложение", "Модульный монолит", "REST-концепция", "SQLite для учебного MVP"]),
            ("Качество", ["Usability", "Reliability", "Maintainability", "Extensibility"]),
        ],
    )
    build_final_deck()


if __name__ == "__main__":
    main()
