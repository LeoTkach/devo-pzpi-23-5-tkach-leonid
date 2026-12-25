#!/usr/bin/env python3
"""Звіт ЛР4 DevOps."""

from pathlib import Path

from zvit import ReviewerInfo, StudentInfo, TitlePageConfig, ZvitBuilder, add_title_page, convert_docx_to_pdf

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "pzpi-23-5-tkach-leonid-lab4"
FIG = ROOT / "figures"
OUT = HERE / "DevOps-Ткач Л-лр4.docx"

b = ZvitBuilder()


def p(text, **kw):
    b.add_paragraph(text, **kw)


def fig(name, caption):
    b.add_figure(FIG / name, caption)


def code(path):
    b.add_code((ROOT / path).read_text(encoding="utf-8"))


add_title_page(b, TitlePageConfig(
    report_kind="з лабораторної роботи №4",
    discipline="з дисципліни «Технології DevOps»",
    student=StudentInfo("ПЗПІ-23-5", "Ткач Л. Я."),
    reviewer=ReviewerInfo("Сокорчук І."),
))
b.start_body()

b.add_heading("1 ANSIBLE І TERRAFORM")
b.add_heading("1.1 Мета роботи", level=2)
p("Налаштувати Linux-вузол через Ansible і окремо підняти контейнер Nginx через Terraform. "
  "Керуюча машина це мій Mac. Цільовий вузол це контейнер debian:12 з SSH на порту 2222.")

b.add_heading("1.2 Інвентар і ad-hoc", level=2)
p("У inventory.ini вузол web1 дивиться на 127.0.0.1:2222 під користувачем deployer. "
  "Ключ лежить поруч, у звіт його не кладу. "
  "Спочатку Ansible не зміг створити тимчасовий каталог, бо /home/deployer належав root. "
  "Після chown команда ping повернула pong. df -h показав диск контейнера.")
code("inventory.ini")

b.add_heading("1.3 Playbook", level=2)
p("site.yml ставить curl, git, htop, ca-certificates, nginx і docker.io. "
  "Потім запускає nginx і кладе шаблон nginx.conf.j2. "
  "У контейнері немає systemd, тому handler перезапускає nginx через service, а не reload.")
code("site.yml")
code("templates/nginx.conf.j2")
p("Перший прогін закінчився ok=6 changed=5. Другий прогін дав changed=0. "
  "Це і є перевірка ідемпотентності. curl всередині вузла повернув рядок "
  "Configured via Ansible IaC! Domain: devops-lab.local.")
fig("play1.png", "Рисунок 4.1 - Перший запуск playbook")
fig("play2.png", "Рисунок 4.2 - Повторний запуск, changed=0")

b.add_heading("1.4 Terraform", level=2)
p("У main.tf провайдер Docker. Образ nginx:alpine, контейнер terraform-managed-nginx, "
  "порт хоста 18083. Провайдер 3.0.2 не підійшов до поточного Docker API, поставив 3.6.2.")
code("terraform/main.tf")
p("terraform apply створив образ і контейнер. Запит на http://127.0.0.1:18083/ повернув 200 "
  "і стандартну сторінку nginx.")
fig("terraform-nginx.png", "Рисунок 4.3 - Nginx, піднятий Terraform")

b.add_heading("1.5 Відповіді на контрольні питання", level=2)
p("IaC описує саму інфраструктуру, машини, мережі, контейнери. "
  "Configuration management уже налаштовує систему всередині, пакети і файли.")
p("Ідемпотентність означає, що повторний запуск не змінює вже досягнутий стан. "
  "Ansible ходить по SSH і не ставить агента на вузол. Puppet і Chef агента ставлять.")
p("Handler спрацьовує лише коли задача з notify реально щось змінила. "
  "terraform.tfstate зберігає відповідність ресурсів і реальних об'єктів. "
  "Його не варто губити і не варто світити, бо там можуть бути адреси і параметри.")

b.add_heading("Висновки", level=2)
p("Ansible по SSH поставив nginx і після другого запуску нічого не змінював. "
  "Terraform окремо підняв контейнер nginx:alpine. Обидва способи дали робочу вебсторінку.")

b.add_heading("ПЕРЕЛІК ВИКОРИСТАНИХ ДЖЕРЕЛ")
p("1. Ansible Documentation. URL: https://docs.ansible.com/ansible/latest/index.html (дата звернення: 25.12.2026).")
p("2. Terraform Documentation. URL: https://developer.hashicorp.com/terraform/docs (дата звернення: 25.12.2026).")
p("3. Ansible for DevOps. URL: https://www.ansiblefordevops.com/ (дата звернення: 25.12.2026).")
p("4. Сокорчук І. П. Методичні вказівки до лабораторної роботи № 4 "
  "з дисципліни «Технології DevOps». Харків : ХНУРЕ, 2026.")

b.save(OUT)
print("Saved:", OUT)
print("Saved:", convert_docx_to_pdf(OUT))
