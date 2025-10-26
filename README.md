# Работа с репозиториями - CSV анализ

Проект для анализа данных репозиториев из CSV файла.

## Структура проекта

### Классы

#### 1. CSVReader (`csv_reader.py`)
Класс для чтения данных из CSV файла.

**Методы:**
- `read()` - читает данные из файла
- `get_headers()` - возвращает заголовки
- `get_data()` - возвращает все данные

**Пример:**
```python
from csv_reader import CSVReader

reader = CSVReader('repositories.csv')
data = reader.read()
```

#### 2. DataQuery (`data_query.py`)
Класс для выбора, сортировки и группировки данных.

**Особенности:**
- Выполняет операции в оптимальном порядке (filter → sort → group_by → select)
- Обрабатывает ошибки и предлагает похожие поля
- Поддерживает цепочки вызовов (method chaining)

**Методы:**
- `select(fields)` - выбирает поля
- `sort(field, reverse=False)` - сортирует по полю
- `group_by(field)` - группирует по полю
- `filter(field, condition)` - фильтрует по условию
- `execute()` - выполняет все операции
- `reset()` - сбрасывает операции

**Пример:**
```python
from data_query import DataQuery

query = DataQuery(data, headers)
result = (query
    .filter('language', lambda x: x == 'Python')
    .sort('stars', reverse=True)
    .select(['name', 'stars'])
    .execute())
```

#### 3. User (`user.py`)
Класс пользователя для сохранения запросов.

**Методы:**
- `save_query(name, query_obj)` - сохраняет запрос
- `get_query(name)` - получает запрос
- `list_queries()` - список всех запросов
- `apply_saved_query(name, query_obj)` - применяет сохранённый запрос
- `save_to_file(filepath)` - сохраняет в JSON
- `load_from_file(filepath)` - загружает из JSON

**Пример:**
```python
from user import User

user = User("Иван")
user.save_query('my_query', query)
user.apply_saved_query('my_query', new_query)
```

#### 4. Statistics (`statistics.py`)
Класс для вычисления статистик.

**Методы:**
- `median_size()` - медиана размера репозитория
- `most_starred()` - репозиторий с максимальным количеством звёзд
- `repos_without_language()` - репозитории без языка
- `top_commits(n=10)` - топ-N по коммитам
- `language_distribution()` - распределение по языкам
- `average_stars_by_language()` - средние звёзды по языкам
- `total_forks_and_stars()` - общее количество форков и звёзд
- `largest_repos(n=5)` - самые большие репозитории
- `get_all_stats()` - вычисляет все статистики
- `save_to_csv(filepath)` - сохраняет в CSV
- `save_to_json(filepath)` - сохраняет в JSON

**Пример:**
```python
from statistics import Statistics

stats = Statistics(data)
median = stats.median_size()
top = stats.top_commits(10)
stats.save_to_json('stats.json')
```

## Запуск

```bash
python main.py
```

## Файлы

- `repositories.csv` - исходные данные
- `csv_reader.py` - класс для чтения CSV
- `data_query.py` - класс для запросов
- `user.py` - класс пользователя
- `statistics.py` - класс статистик
- `main.py` - пример использования

## Возможности

1. ✅ Чтение CSV (встроенная библиотека csv)
2. ✅ Выбор, сортировка, группировка данных
3. ✅ Оптимальный порядок выполнения операций
4. ✅ Обработка ошибок с подсказками
5. ✅ Сохранение запросов пользователя
6. ✅ Вычисление различных статистик
7. ✅ Сохранение результатов в CSV и JSON

