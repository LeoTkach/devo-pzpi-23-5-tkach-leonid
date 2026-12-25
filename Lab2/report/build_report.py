#!/usr/bin/env python3
"""Звіт ЛР2 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
FIG = HERE.parent / "pzpi-23-5-tkach-leonid-lab2" / "figures"
OUT = HERE / "DevOps-Ткач Л-лр2.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


def fig(name, caption):
    b.add_figure(FIG / name, caption)


add_title_page(b, TitlePageConfig(
    report_kind="з лабораторної роботи №2",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 OPENCART 3.0 НА LAMP У DEBIAN")
b.add_heading("1.1 Мета роботи", level=2)
p("Поставити стек LAMP і розгорнути OpenCart 3.0.3.8. "
  "Працював у контейнері debian:10. Звичайні дзеркала Buster уже в архіві, "
  "тому sources.list переписав на archive.debian.org.")

b.add_heading("1.2 Пакети і служби", level=2)
p("Поставив apache2, mariadb-server і php7.3 з потрібними модулями. "
  "Окремо доставив php7.3-fpm, gd, mysql, mbstring, zip, xml і libapache2-mod-php7.3. "
  "php -v показав PHP 7.3.31. Apache 2.4.59. MariaDB 10.3.39.")
p("systemctl у контейнері немає, служби підняв через service mysql start і service apache2 start. "
  "mysqladmin status відповів, що сервер живий. apache2 status теж показав running.")

b.add_heading("1.3 База і Apache", level=2)
p("У MariaDB створив базу opencart і користувача Lv-2026DevOps з тим самим паролем, "
  "як у методичці. Права видав і для localhost, і для %. SHOW DATABASES показав opencart.")
p("У apache2.conf замінив AllowOverride None на AllowOverride All, попередньо зробив копію файлу. "
  "Увімкнув rewrite, proxy_fcgi і конфіг php7.3-fpm. "
  "Після рестарту Apache знову відповідав на 80 порт.")

b.add_heading("1.4 OpenCart", level=2)
p("Архів 3.0.3.8 завантажив з GitHub, каталог upload переніс у /var/www/html/opencart. "
  "З шаблонів зробив config.php і admin/config.php. Власником поставив www-data.")
p("Майстер установки відкрив на http://127.0.0.1:18082/opencart/install/. "
  "На третьому кроці вказав localhost, базу opencart, користувача Lv-2026DevOps, "
  "адміна admin і пароль Lv-2026DevOps. Четвертий крок написав Installation complete.")
p("Після цього каталог install видалив. Повторний запит на /opencart/install/ дав 404. "
  "Вітрина відкривається як Your Store, адмінка показує форму входу.")
fig("store.png", "Рисунок 2.1 - Головна сторінка магазину після установки")
fig("admin.png", "Рисунок 2.2 - Форма входу в адмінку OpenCart")

b.add_heading("1.5 Відповіді на контрольні питання", level=2)
p("LAMP це Linux, Apache, MySQL або MariaDB і PHP. "
  "Модуль libapache2-mod-php крутить PHP всередині процесу Apache. "
  "PHP-FPM тримає окремий пул процесів, Apache лише передає йому запит.")
p("AllowOverride All дозволяє .htaccess змінювати правила каталогу. OpenCart цим користується. "
  "Власник www-data потрібен, щоб вебсервер міг писати кеш, логи і картинки.")
p("Каталог install після установки прибирають, щоб сторонній не запустив майстер ще раз. "
  "Користувача створюють через CREATE USER, права дають через GRANT ALL PRIVILEGES.")

b.add_heading("Висновки", level=2)
p("На Debian 10 підняв Apache, MariaDB і PHP 7.3. "
  "OpenCart пройшов веб-установку, вітрина і адмінка відкриваються. "
  "Каталог install після цього прибраний.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. OpenCart Documentation. URL: https://docs.opencart.com/ (дата звернення: 25.12.2026).")
p("2. Apache HTTP Server 2.4. URL: https://httpd.apache.org/docs/2.4/ (дата звернення: 25.12.2026).")
p("3. MariaDB Documentation. URL: https://mariadb.com/kb/en/documentation/ (дата звернення: 25.12.2026).")
p("4. Сокорчук І. П. Методичні вказівки до лабораторної роботи № 2 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
