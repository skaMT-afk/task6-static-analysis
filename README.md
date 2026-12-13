# ДЗ 6. Статический анализ и CI

Тю Максим, БПИ246. Проект содержит Python-клиент, тесты pytest и Java-сервер для системных тестов.

[Аналитический отчёт](ANALYTICAL_REPORT.md) · [Результаты локального запуска](FACTUAL_REPORT.md)

## Запуск

В активном окружении Python 3.12 с установленной Java 21 выполнить из корня проекта:

```bash
python -m pip install -r requirements.txt -r requirements-analysis.txt
bash scripts/static-analysis.sh
```

Скрипт последовательно запускает Black, Flake8, проверку когнитивной сложности, Pyrefly, Vulture, Bandit и pytest. GitHub Actions выполняет те же команды при push и pull request. После успешного запуска отчёт доступен на странице запуска в Summary и в Artifacts под именем `static-analysis-report`.
