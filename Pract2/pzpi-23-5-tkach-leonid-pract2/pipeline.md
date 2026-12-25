# CI/CD для варіанта 5

Корпоративна CMS новинарного порталу: Django, MariaDB, Varnish Cache.

Конвеєр: lint, unit-тести, збірка Docker-образу, staging, production, інвалідація кешу Varnish.

Стратегія викладки: Blue-Green. Відкат повертає трафік на попереднє середовище.
