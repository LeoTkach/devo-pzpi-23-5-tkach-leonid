#!/usr/bin/env python3
"""Звіт ПЗ2 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
OUT = HERE / "DevOps-Ткач Л-пз2.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


add_title_page(b, TitlePageConfig(
    report_kind="з практичного заняття №2",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 CI/CD ДЛЯ ВАРІАНТА 5")
b.add_heading("1.1 Завдання", level=2)
p("Варіант 5. Корпоративна CMS новинарного порталу на Python Django, MariaDB і Varnish Cache. "
  "Короткий деплой уночі допустимий, але пріоритет за нульовим простоєм. "
  "Після нової версії треба скинути кеш Varnish.")

b.add_heading("1.2 Конвеєр", level=2)
p("Беру GitHub Actions, бо код і так лежатиме на GitHub. "
  "Етап CI такий. Спочатку lint через flake8 або ruff. Потім unit-тести Django. "
  "Далі збірка Docker-образу і push у GitHub Container Registry.")
p("Етап CD такий. Образ їде на staging. Там ганяються інтеграційні тести і перевірка /health. "
  "Якщо все зелене, той самий образ іде на production. "
  "Після перемикання окремий крок чистить кеш Varnish, інакше читачі ще бачитимуть старі сторінки.")
p("Секрети тримаю в GitHub Secrets. Потрібні REGISTRY_TOKEN, DB_PASSWORD, DJANGO_SECRET_KEY "
  "і SSH ключ або kubeconfig для викладки. У логи ці значення не друкую.")

b.add_heading("1.3 Стратегія деплою", level=2)
p("Порівняння для цієї CMS таке. Rolling дешевший, але під час викладки частина запитів "
  "може влучити в старий код, а частина в новий. Для новин це терпимо, але кеш тоді ще брудніший.")
p("Blue-Green тримає два середовища. Перемикання швидке, відкат теж швидкий, зате ресурсів треба вдвічі більше.")
p("Canary пускає нову версію спочатку малій частці читачів. Для порталу новин це обережно, "
  "але складніше, бо треба різати трафік і дивитися помилки.")
p("Для варіанта 5 обираю Blue-Green. Нульовий простій тут важливіший за економію однієї машини. "
  "Після перемикання на green одразу інвалідую Varnish. Якщо health на green падає, "
  "балансувальник лишає blue і користувачі нічого не помічають.")

b.add_heading("1.4 Health check і rollback", level=2)
p("Додаток відповідає на /health. Перевіряю код 200 і що база відповідає. "
  "Окремо дивлюся частку HTTP 5xx і час відповіді.")
p("План відкату такий. Якщо після перемикання health падає або 5xx ростуть, "
  "трафік повертається на попереднє середовище. Образ там уже запущений, тому відкат швидкий. "
  "Міграції бази роблю сумісними назад хоча б на один реліз, інакше старий код не встане на нову схему.")

b.add_heading("Висновки", level=2)
p("Для новинного Django-порталу зібрав конвеєр від lint до production. "
  "Стратегія Blue-Green дає швидкий відкат. Окремий крок після деплою чистить Varnish.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. GitHub Actions documentation. URL: https://docs.github.com/en/actions (дата звернення: 25.12.2026).")
p("2. Django deployment checklist. URL: https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/ (дата звернення: 25.12.2026).")
p("3. Varnish Cache documentation. URL: https://varnish-cache.org/docs/ (дата звернення: 25.12.2026).")
p("4. Сокорчук І. П. Методичні вказівки до практичного заняття № 2 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
