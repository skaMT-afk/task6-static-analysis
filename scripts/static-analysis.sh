#!/usr/bin/env bash
set -euo pipefail

report=${1:-FACTUAL_REPORT.md}

{
    printf '# Результаты статического анализа и тестов\n\n'
    printf 'Дата запуска (UTC): %s\n\n' "$(date -u +'%Y-%m-%d %H:%M:%S')"
    if [[ ${GITHUB_ACTIONS:-} == true ]]; then
        printf 'Среда запуска: GitHub Actions\n\n'
    else
        printf 'Среда запуска: локальная\n\n'
    fi
    printf 'Версия Python: %s\n\n' "$(python --version)"
    if [[ -n ${GITHUB_SHA:-} ]]; then
        printf 'Коммит: `%s`\n\n' "$GITHUB_SHA"
    fi
} > "$report"

run_check() {
    local title=$1
    shift
    local status=0

    {
        printf '## %s\n\n' "$title"
        printf '````text\n$'
        printf ' %q' "$@"
        printf '\n'
    } >> "$report"

    if "$@" 2>&1 | tee -a "$report"; then
        status=0
    else
        status=$?
    fi

    printf '\n````\n\nКод завершения: **%s**\n\n' "$status" >> "$report"
    return "$status"
}

run_check '1. Black' black --check --diff src tests vulture_whitelist.py
run_check '2. Flake8' flake8 src --extend-ignore=CCR001
run_check '3. Когнитивная сложность' flake8 src --max-cognitive-complexity=7 --select=CCR001
run_check '4. Pyrefly' pyrefly check --config pyrefly.toml
run_check '5. Vulture' vulture src vulture_whitelist.py
run_check '6. Bandit' bandit -r src
run_check '7. Pytest' python -m pytest -q
