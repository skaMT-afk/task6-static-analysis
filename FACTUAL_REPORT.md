# Результаты статического анализа и тестов

Дата запуска (UTC): 2026-12-13 19:26:37

Среда запуска: локальная

Версия Python: Python 3.12.16

## 1. Black

````text
$ black --check --diff src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
17 files would be left unchanged.

````

Код завершения: **0**

## 2. Flake8

````text
$ flake8 src --extend-ignore=CCR001

````

Код завершения: **0**

## 3. Когнитивная сложность

````text
$ flake8 src --max-cognitive-complexity=7 --select=CCR001

````

Код завершения: **0**

## 4. Pyrefly

````text
$ pyrefly check --config pyrefly.toml
 INFO Checking project configured at `/workspace/scratch/4fcb8f15250d/task6/pyrefly.toml`
 INFO 0 errors

````

Код завершения: **0**

## 5. Vulture

````text
$ vulture src vulture_whitelist.py

````

Код завершения: **0**

## 6. Bandit

````text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-13 19:26:39.293966+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 527
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

````

Код завершения: **0**

## 7. Pytest

````text
$ python -m pytest -q
.......................................................................  [100%]
71 passed in 8.72s

````

Код завершения: **0**

