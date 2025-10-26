from csv_reader import CSVReader
from data_query import DataQuery
from user import User
from statistics import Statistics


def main():
    print("=" * 70)
    print("РАБОТА С РЕПОЗИТОРИЯМИ")
    print("=" * 70)
    
    print("\n1. Чтение данных из CSV файла...")
    reader = CSVReader('repositories.csv')
    data = reader.read()
    headers = reader.get_headers()
    print(f"Загружено {len(data)} репозиториев")
    print(f"Доступные поля: {', '.join(headers)}")
    
    print("\n2. Примеры запросов к данным:")
    
    print("\n   Пример 1: Топ-5 репозиториев по звёздам")
    query1 = DataQuery(data, headers)
    result1 = query1.sort('stars', reverse=True).execute()
    for i, repo in enumerate(result1[:5], 1):
        print(f"   {i}. {repo['name']} - {repo['stars']} звёзд")
    
    print("\n   Пример 2: Группировка по языкам программирования")
    query2 = DataQuery(data, headers)
    result2 = query2.group_by('language').execute()
    for lang, repos in list(result2.items())[:5]:
        print(f"   {lang or 'Без языка'}: {len(repos)} репозиториев")
    
    print("\n   Пример 3: Python репозитории с > 60000 звёзд")
    query3 = DataQuery(data, headers)
    result3 = (query3
               .filter('language', lambda x: x == 'Python')
               .filter('stars', lambda x: x and x > 60000)
               .select(['name', 'stars', 'language'])
               .sort('stars', reverse=True)
               .execute())
    for repo in result3:
        print(f"   {repo['name']} - {repo['stars']} звёзд")
    
    print("\n   Пример 4: Обработка ошибки с несуществующим полем")
    try:
        query4 = DataQuery(data, headers)
        query4.sort('starss').execute()
    except ValueError as e:
        print(f"   {str(e)[:100]}...")
    
    print("\n3. Работа с пользователем:")
    user = User("Иван")
    
    print("\n   Сохранение запроса...")
    query_for_save = DataQuery(data, headers)
    query_for_save.sort('stars', reverse=True).select(['name', 'stars', 'language'])
    user.save_query('top_repos', query_for_save)
    
    print("\n   Применение сохранённого запроса 'top_repos':")
    new_query = DataQuery(data, headers)
    user.apply_saved_query('top_repos', new_query)
    saved_result = new_query.execute()
    for i, repo in enumerate(saved_result[:3], 1):
        print(f"   {i}. {repo['name']} ({repo['language']}) - {repo['stars']} звёзд")
    
    print(f"\n   Все сохранённые запросы: {user.list_queries()}")
    
    print("\n4. Вычисление статистик:")
    stats = Statistics(data)
    
    median = stats.median_size()
    print(f"\n   Медиана размера репозитория: {median}")
    
    most_starred = stats.most_starred()
    print(f"   Самый популярный репозиторий: {most_starred['name']} ({most_starred['stars']} звёзд)")
    
    no_lang = stats.repos_without_language()
    print(f"   Репозитории без языка: {len(no_lang)}")
    for repo in no_lang[:3]:
        print(f"     - {repo['name']}")
    
    top_commits = stats.top_commits(10)
    print(f"\n   Топ-10 репозиториев по коммитам:")
    for i, repo in enumerate(top_commits, 1):
        print(f"     {i}. {repo['name']} - {repo['commits']} коммитов")
    
    lang_dist = stats.language_distribution()
    print(f"\n   Распределение по языкам:")
    for lang, count in sorted(lang_dist.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"     {lang or 'Без языка'}: {count} репозиториев")
    
    avg_stars = stats.average_stars_by_language()
    print(f"\n   Средние звёзды по языкам (топ-5):")
    for lang, avg in sorted(avg_stars.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"     {lang}: {avg:.0f} звёзд")
    
    print("\n5. Сохранение статистик:")
    stats.get_all_stats()
    stats.save_to_csv('statistics.csv')
    stats.save_to_json('statistics.json')
    
    print("\n" + "=" * 70)
    print("ГОТОВО!")
    print("=" * 70)


if __name__ == '__main__':
    main()
