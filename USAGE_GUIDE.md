# Руководство по использованию системы анализа репозиториев

## Быстрый старт

```python
from csv_reader import CSVReader
from data_query import DataQuery
from statistics import Statistics

# 1. Читаем данные
reader = CSVReader('repositories.csv')
data = reader.read()
headers = reader.get_headers()

# 2. Делаем запрос
query = DataQuery(data, headers)
result = query.filter('language', lambda x: x == 'Python').sort('stars', reverse=True).execute()

# 3. Вычисляем статистики
stats = Statistics(data)
median = stats.median_size()
stats.save_to_json('stats.json')
```

## Описание классов

### 1. CSVReader - Чтение CSV файлов

Простой класс для чтения CSV файлов с автоматическим преобразованием типов.

**Методы:**
- `read()` - читает файл и возвращает список словарей
- `get_headers()` - возвращает список заголовков
- `get_data()` - возвращает загруженные данные

**Особенности:**
- Автоматически преобразует числа в int
- Пустые строки преобразует в None
- Обрабатывает неполные строки

```python
reader = CSVReader('repositories.csv')
data = reader.read()
print(f"Загружено {len(data)} записей")
```

### 2. DataQuery - Запросы к данным

Класс для построения сложных запросов с автоматической оптимизацией.

**Методы:**
- `select(fields)` - выбирает только указанные поля
- `sort(field, reverse=False)` - сортирует по полю
- `group_by(field)` - группирует по полю
- `filter(field, condition)` - фильтрует данные
- `execute()` - выполняет все операции
- `reset()` - сбрасывает операции

**Порядок оптимизации операций:**
1. filter (уменьшает объём данных)
2. sort (сортировка меньшего набора быстрее)
3. group_by (группировка отсортированных данных)
4. select (выбор полей в конце)

**Примеры:**

```python
# Простой запрос
query = DataQuery(data, headers)
result = query.sort('stars', reverse=True).execute()

# Цепочка операций
result = (DataQuery(data, headers)
    .filter('language', lambda x: x == 'Python')
    .filter('stars', lambda x: x and x > 50000)
    .sort('commits', reverse=True)
    .select(['name', 'stars', 'commits'])
    .execute())

# Группировка
grouped = (DataQuery(data, headers)
    .filter('stars', lambda x: x and x > 10000)
    .group_by('language')
    .execute())
# Результат: {'Python': [...], 'JavaScript': [...]}
```

**Обработка ошибок:**

При указании несуществующего поля, система:
1. Выдаст ошибку с перечислением несуществующих полей
2. Покажет все доступные поля
3. Предложит похожие поля (используя difflib)

```python
try:
    query.sort('starss').execute()  # Опечатка
except ValueError as e:
    print(e)
    # Ошибка: несуществующие поля: starss
    # Доступные поля: name, language, stars, ...
    # Предложения: 'starss' -> возможно вы имели в виду: stars
```

### 3. User - Управление запросами пользователя

Класс для сохранения и повторного использования запросов.

**Методы:**
- `save_query(name, query_obj)` - сохраняет запрос
- `get_query(name)` - получает сохранённый запрос
- `list_queries()` - список всех сохранённых запросов
- `apply_saved_query(name, query_obj)` - применяет сохранённый запрос
- `save_to_file(filepath)` - сохраняет в JSON файл
- `load_from_file(filepath)` - загружает из JSON файла

**Примеры:**

```python
user = User("Анна")

# Сохраняем запрос
query = DataQuery(data, headers)
query.filter('language', lambda x: x == 'Python').sort('stars', reverse=True)
user.save_query('python_top', query)

# Применяем сохранённый запрос
new_query = DataQuery(data, headers)
user.apply_saved_query('python_top', new_query)
result = new_query.execute()

# Список запросов
print(user.list_queries())  # ['python_top']

# Сохранение в файл
user.save_to_file('anna_queries.json')
user.load_from_file('anna_queries.json')
```

**Ограничения:**
- Filter с функциями не сериализуются (не сохраняются в файл)
- При применении сохранённого запроса filter операции пропускаются

### 4. Statistics - Вычисление статистик

Класс для вычисления различных статистик по данным.

**Методы:**

**Базовые статистики:**
- `median_size()` - медиана размера репозитория
- `most_starred()` - репозиторий с максимальным количеством звёзд
- `repos_without_language()` - репозитории без указанного языка
- `top_commits(n=10)` - топ-N репозиториев по коммитам

**Дополнительные статистики:**
- `language_distribution()` - распределение по языкам
- `average_stars_by_language()` - средние звёзды по языкам
- `total_forks_and_stars()` - общие форки и звёзды
- `largest_repos(n=5)` - самые большие репозитории

**Сохранение:**
- `get_all_stats()` - вычисляет все статистики
- `save_to_csv(filepath)` - сохраняет в CSV
- `save_to_json(filepath)` - сохраняет в JSON

**Примеры:**

```python
stats = Statistics(data)

# Отдельные статистики
median = stats.median_size()
most_starred = stats.most_starred()
top10 = stats.top_commits(10)

# Все статистики
all_stats = stats.get_all_stats()

# Сохранение
stats.save_to_csv('statistics.csv')
stats.save_to_json('statistics.json')
```

## Примеры использования

### Пример 1: Анализ Python репозиториев

```python
reader = CSVReader('repositories.csv')
data = reader.read()
headers = reader.get_headers()

# Находим топ Python репозиториев
query = DataQuery(data, headers)
python_repos = (query
    .filter('language', lambda x: x == 'Python')
    .sort('stars', reverse=True)
    .select(['name', 'stars', 'size'])
    .execute())

for repo in python_repos[:5]:
    print(f"{repo['name']}: {repo['stars']} звёзд")
```

### Пример 2: Группировка по языкам

```python
query = DataQuery(data, headers)
by_language = query.group_by('language').execute()

for lang, repos in by_language.items():
    print(f"{lang or 'Без языка'}: {len(repos)} репозиториев")
```

### Пример 3: Сохранение запросов пользователя

```python
user = User("Иван")

# Создаём и сохраняем запрос
query = DataQuery(data, headers)
query.filter('stars', lambda x: x and x > 100000).sort('stars', reverse=True)
user.save_query('popular_repos', query)

# Позже применяем
new_query = DataQuery(data, headers)
user.apply_saved_query('popular_repos', new_query)
result = new_query.execute()
```

### Пример 4: Полный анализ с статистиками

```python
# Читаем данные
reader = CSVReader('repositories.csv')
data = reader.read()
headers = reader.get_headers()

# Фильтруем данные
query = DataQuery(data, headers)
filtered = (query
    .filter('stars', lambda x: x and x > 50000)
    .execute())

# Вычисляем статистики по отфильтрованным данным
stats = Statistics(filtered)
stats.get_all_stats()
stats.save_to_json('popular_repos_stats.json')
```

## Структура данных repositories.csv

Файл содержит следующие поля:
- `name` - название репозитория
- `language` - язык программирования (может быть пустым)
- `stars` - количество звёзд
- `forks` - количество форков
- `size` - размер репозитория
- `commits` - количество коммитов
- `description` - описание репозитория

## Запуск примеров

```bash
# Основной демонстрационный файл
python3 main.py

# Дополнительные примеры
python3 examples.py
```

## Файлы проекта

- `repositories.csv` - исходные данные (50 репозиториев)
- `csv_reader.py` - класс для чтения CSV
- `data_query.py` - класс для запросов с оптимизацией
- `user.py` - класс для управления запросами пользователя
- `statistics.py` - класс для вычисления статистик
- `main.py` - основные примеры использования
- `examples.py` - дополнительные примеры
- `README.md` - краткое описание проекта
- `USAGE_GUIDE.md` - подробное руководство (этот файл)

## Особенности реализации

### Простота
- Используется только встроенная библиотека `csv`
- Для подсказок используется `difflib` (встроенная)
- Нет сложных зависимостей

### Оптимизация
- Автоматический порядок операций для максимальной скорости
- Фильтрация выполняется первой (уменьшает объём данных)
- Выбор полей выполняется последним

### Обработка ошибок
- Валидация полей перед выполнением
- Интеллектуальные подсказки при опечатках
- Обработка None значений

### Гибкость
- Метод chaining для удобства
- Группировка возвращает словарь
- Фильтрация через lambda-функции

## Советы по использованию

1. **Используйте method chaining** для читаемости:
```python
result = (query
    .filter('language', lambda x: x == 'Python')
    .sort('stars', reverse=True)
    .select(['name', 'stars'])
    .execute())
```

2. **Сохраняйте запросы** для повторного использования:
```python
user.save_query('my_favorite', query)
```

3. **Вычисляйте статистики после фильтрации**:
```python
filtered = query.filter(...).execute()
stats = Statistics(filtered)
```

4. **Сохраняйте результаты** в удобном формате:
```python
stats.save_to_json('results.json')  # Для программной обработки
stats.save_to_csv('results.csv')    # Для Excel/таблиц
```

## Возможные улучшения

1. Добавить поддержку JOIN операций
2. Реализовать агрегатные функции (SUM, AVG, COUNT)
3. Добавить экспорт в другие форматы (Excel, HTML)
4. Реализовать кэширование результатов
5. Добавить визуализацию статистик

