#!/usr/bin/env python3
"""Звіт ЛР3 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "pzpi-23-5-tkach-leonid-lab3"
FIG = ROOT / "figures"
OUT = HERE / "DevOps-Ткач Л-лр3.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


def fig(name, caption):
    b.add_figure(FIG / name, caption)


def code(path):
    b.add_code((ROOT / path).read_text(encoding="utf-8"))


add_title_page(b, TitlePageConfig(
    report_kind="з лабораторної роботи №3",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 DOCKER ОБРАЗ APACHE НА ALPINE")
b.add_heading("1.1 Мета роботи", level=2)
p("Зібрати свій образ з Apache на Alpine, прокинути порт і зберегти логи на хост через bind mount.")

b.add_heading("1.2 Файли", level=2)
p("У public_html поклав index.html з ПІБ і групою та окрему сторінку 404.html. "
  "У Dockerfile базовий образ alpine:3.20. Пакети ставлю одним RUN через apk add --no-cache. "
  "Apache стартує командою httpd -D FOREGROUND, інакше контейнер одразу завершиться.")
code("Dockerfile")
code("public_html/index.html")

b.add_heading("1.3 Збірка і запуск", level=2)
p("docker build -t my-apache-alpine:v1 . пройшов без помилок. "
  "Мій образ важить 23.8 МБ. Офіційний httpd:2.4 важить 208 МБ.")
fig("images.png", "Рисунок 3.1 - Розмір свого образу і офіційного httpd")
p("Порт 8080 на машині вже був зайнятий, тому контейнер відкрив на 18080. "
  "curl на головну повернув HTML з прізвищем і групою. Запит /missing віддав мою сторінку 404.")
fig("index.png", "Рисунок 3.2 - Сторінка з контейнера")

b.add_heading("1.4 Том і процеси", level=2)
p("Другий контейнер запустив з томом ./host_logs:/var/log/apache2 на порту 8081. "
  "Після двох запитів у каталозі з'явились access.log і error.log.")
fig("access.png", "Рисунок 3.3 - access.log на хості після bind mount")
p("docker exec web_server ps aux показав головний процес httpd -D FOREGROUND і робочі процеси apache. "
  "Після перевірки контейнери зупинив і видалив.")

b.add_heading("1.5 Відповіді на контрольні питання", level=2)
p("Alpine маленький, тому образ легший і в ньому менше зайвих пакетів. "
  "CMD задає команду за замовчуванням, ENTRYPOINT задає сам виконуваний файл. "
  "Якщо вказати обидва, CMD стає аргументами для ENTRYPOINT.")
p("Без FOREGROUND Apache іде в фон, Docker бачить, що головний процес закінчився, і гасить контейнер. "
  "Bind mount чіпляє каталог хоста. Named volume живе в Docker і зручний, коли шлях на хості не важливий.")
p("apk add і очищення кешу краще тримати в одному RUN, щоб шар не роздувався проміжними файлами.")

b.add_heading("Висновки", level=2)
p("З Alpine зібрав робочий образ Apache розміром 23.8 МБ. "
  "Сайт відкривається, 404 своя, логи з bind mount лишаються на хості.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. Dockerfile best practices. URL: https://docs.docker.com/develop/develop-images/dockerfile_best-practices/ (дата звернення: 25.12.2026).")
p("2. Alpine Package Keeper. URL: https://wiki.alpinelinux.org/wiki/Alpine_Package_Keeper (дата звернення: 25.12.2026).")
p("3. Apache HTTP Server 2.4. URL: https://httpd.apache.org/docs/2.4/ (дата звернення: 25.12.2026).")
p("4. Сокорчук І. П. Методичні вказівки до лабораторної роботи № 3 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
