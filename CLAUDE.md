# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# Продажи

## Команды
pandas установлен только в Anaconda; в системном и Homebrew `python3` его нет.

```sh
/opt/anaconda3/bin/python3 scripts/revenue_by_city.py
```

Сборки, линтера и тестов в проекте нет.

## Данные
- data/sales.csv: продажи (date, city, category, qty, revenue). Только чтение, не изменять.

## Структура
Каждый скрипт в scripts/ самостоятельный: читает CSV по пути относительно своего файла (`Path(__file__)`), поэтому запускается из любой папки. Образец — scripts/revenue_by_city.py: расчёт в функции, возвращающей DataFrame, со строкой «Итого»; вывод под `__main__`.

## Правила
- Отвечай по-русски, коротко.
- Расчёты делай на Python (pandas), скрипты складывай в scripts/.
- Отчёты сохраняй в reports/ в формате HTML (папки пока нет — создай при первом отчёте).

## Проверка
- Сумма по разрезам должна совпадать с общей выручкой. Общую выручку считай напрямую из CSV, а не суммой уже сгруппированной таблицы.
