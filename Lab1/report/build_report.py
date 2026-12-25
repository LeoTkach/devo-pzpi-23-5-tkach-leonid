#!/usr/bin/env python3
"""Звіт ЛР1 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "pzpi-23-5-tkach-leonid-lab1"
FIG = ROOT / "figures"
OUT = HERE / "DevOps-Ткач Л-лр1.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


def fig(name, caption):
    b.add_figure(FIG / name, caption)


add_title_page(b, TitlePageConfig(
    report_kind="з лабораторної роботи №1",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 РОБОТА З CLI У DEBIAN GNU/LINUX")
b.add_heading("1.1 Мета роботи", level=2)
p("Навчитися працювати з файловою системою Debian через термінал, виставляти права, "
  "керувати процесами і дивитися логи. Середовище підняв у контейнері debian:12.")

b.add_heading("1.2 Каталоги і файл конфігурації", level=2)
p("У домашньому каталозі створив ~/devops_lab з підкаталогами app, logs і config. "
  "У config/app.conf записав ENVIRONMENT=production, PORT=8080, LOG_LEVEL=debug і MAX_CONNECTIONS=100. "
  "grep -E \"debug|production\" показав два рядки, ENVIRONMENT і LOG_LEVEL.")
p("Файл скопіював у app/app.conf.bak. Порожній logs/app.log створив заздалегідь, "
  "інакше символьне посилання вело б у нікуди. Посилання лежить як ~/devops_lab/app.log.")

b.add_heading("1.3 Користувач, група і права", level=2)
p("Додав групу devops_team і користувача devuser з оболонкою /bin/bash. "
  "id devuser показав, що він уже в цій групі. "
  "chown -R віддав ~/devops_lab користувачу devuser і групі devops_team.")
p("Права на каталог виставив двома способами. Спочатку chmod 750, потім те саме символами "
  "chmod u=rwx,g=rx,o=. ls -ld показав drwxr-x---.")

b.add_heading("1.4 Процеси", level=2)
p("Фоновий скрипт timestamp_writer.sh кожні 5 секунд дописує дату в logs/timestamp.log. "
  "Запустив його через nohup. pgrep знайшов PID 498. "
  "top -b -n 1 -o %MEM відсортував процеси за пам'яттю.")
p("kill -TERM 498 процес не зупинив, бо bash у циклі зі sleep інколи переживає TERM. "
  "Після цього процес уже не було в списку, окремий SIGKILL не знадобився. "
  "У timestamp.log лишились три мітки часу з кроком близько 5 секунд.")
fig("run.png", "Рисунок 1.1 - Фрагмент виконання команд лабораторної")

b.add_heading("1.5 Логи і підрахунок файлів", level=2)
p("journalctl у контейнері немає, systemd не запущений. Замість нього переглянув /var/log. "
  "Там є dpkg.log після встановлення пакетів. "
  "find /etc -type f -name \"*.conf\" | wc -l порахував 28 файлів.")

b.add_heading("1.6 Відповіді на контрольні питання", level=2)
p("Жорстке посилання це ще одне ім'я того самого inode. Символьне зберігає шлях до цілі "
  "і ламається, якщо ціль прибрати.")
p("Щоб нові файли мали права 640, umask має бути 026. Тоді з 666 знімаються біти запису для групи "
  "і всі біти для інших.")
p("SIGTERM просить процес завершитись і дає йому прибрати за собою. SIGKILL ядро вбиває одразу, "
  "процес цей сигнал перехопити не може.")
p("/etc тримає конфігурації служб. /var/log тримає журнали. "
  "Щоб записати stdout і stderr в один файл, пишуть command > file 2>&1.")

b.add_heading("Висновки", level=2)
p("У Debian 12 зібрав каталог проєкту, завів користувача і групу, виставив права 750. "
  "Фоновий запис часу знайшов через pgrep і зупинив. "
  "journalctl у контейнері недоступний, тому дивився звичайні файли в /var/log.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. Debian Administrator's Handbook. URL: https://debian-handbook.info/ (дата звернення: 25.12.2026).")
p("2. Debian Reference Manual. URL: https://www.debian.org/doc/manuals/debian-reference/ (дата звернення: 25.12.2026).")
p("3. Linux man pages. URL: https://man7.org/linux/man-pages/ (дата звернення: 25.12.2026).")
p("4. Сокорчук І. П. Методичні вказівки до лабораторної роботи № 1 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
