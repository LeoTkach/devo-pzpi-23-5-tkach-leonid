#!/usr/bin/env python3
"""Звіт ПЗ1 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
FIG = HERE.parent / "pzpi-23-5-tkach-leonid-pract1" / "figures"
OUT = HERE / "DevOps-Ткач Л-пз1.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


def fig(name, caption):
    b.add_figure(FIG / name, caption)


add_title_page(b, TitlePageConfig(
    report_kind="з практичного заняття №1",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 GIT І TRUNK-BASED DEVELOPMENT")
b.add_heading("1.1 Завдання", level=2)
p("Потренувати короткі гілки, злиття і конфлікт. "
  "Код лежить у репозиторії https://github.com/LeoTkach/devo-pzpi-23-5-tkach-leonid.")

b.add_heading("1.2 Гілки", level=2)
p("У main поклав index.html і config.json з env development. "
  "Від цієї точки відвів feature/config і там поставив staging. "
  "Повернувся на main і поставив production. "
  "Окремо від уже зібраного main відвів feature/add-logger і додав logger.js.")

b.add_heading("1.3 Конфлікт", level=2)
p("git merge feature/config у main зупинився на config.json. "
  "Git показав маркери і два варіанти рядка env, production і staging. "
  "Залишив production, бо це значення вже стояло в основній гілці. "
  "Після git add і коміту fix: resolve merge conflict in config злиття закрилось.")
fig("conflict.png", "Рисунок 1.1 - Конфлікт у config.json під час merge")
p("Потім злив feature/add-logger через --no-ff, щоб у графі було видно окрему гілку. "
  "Нижче історія після всіх злиттів.")
fig("log.png", "Рисунок 1.2 - git log --graph --oneline")

b.add_heading("1.4 Що не закрито", level=2)
p("Pull Request і Approve від одногрупника в цьому репозиторії ще не робив, "
  "бо для рецензії потрібен другий учасник. Локально конфлікт і гілки відпрацьовані.")

b.add_heading("Висновки", level=2)
p("На коротких гілках зібрав логер і навмисно зіткнув два варіанти config.json. "
  "Конфлікт розв'язав вручну, історія лишилась читабельною в git log --graph.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. Git documentation. URL: https://git-scm.com/doc (дата звернення: 25.12.2026).")
p("2. Trunk Based Development. URL: https://trunkbaseddevelopment.com/ (дата звернення: 25.12.2026).")
p("3. Сокорчук І. П. Методичні вказівки до практичного заняття № 1 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
