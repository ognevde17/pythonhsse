from csv_reader import CSVReader
from data_query import DataQuery
from user import User
from statistics import Statistics


def quick_demo():
    print("🚀 Быстрый старт - Анализ репозиториев")
    print("=" * 60)
    
    print("\n📖 Шаг 1: Чтение данных...")
    reader = CSVReader('repositories.csv')
    data = reader.read()
    headers = reader.get_headers()
    print(f"✓ Загружено {len(data)} репозиториев")
    
    print("\n🔍 Шаг 2: Топ-5 популярных репозиториев")
    query = DataQuery(data, headers)
    top5 = query.sort('stars', reverse=True).select(['name', 'stars', 'language']).execute()
    for i, repo in enumerate(top5[:5], 1):
        stars = repo.get('stars') or 0
        lang = repo.get('language') or 'N/A'
        print(f"   {i}. {repo['name']} ({lang}) - {stars:,} ⭐")
    
    print("\n🐍 Шаг 3: Python репозитории с > 60k звёзд")
    query = DataQuery(data, headers)
    python = (query
              .filter('language', lambda x: x == 'Python')
              .filter('stars', lambda x: x and x > 60000)
              .sort('stars', reverse=True)
              .execute())
    for repo in python:
        print(f"   • {repo['name']} - {repo['stars']:,} ⭐")
    
    print("\n📊 Шаг 4: Группировка по языкам (топ-5)")
    query = DataQuery(data, headers)
    by_lang = query.group_by('language').execute()
    sorted_langs = sorted(by_lang.items(), key=lambda x: len(x[1]), reverse=True)
    for lang, repos in sorted_langs[:5]:
        print(f"   {lang or '❓ Без языка'}: {len(repos)} репозиториев")
    
    print("\n💾 Шаг 5: Сохранение запроса пользователем")
    user = User("Demo User")
    query = DataQuery(data, headers)
    query.filter('stars', lambda x: x and x > 100000).sort('stars', reverse=True)
    user.save_query('super_popular', query)
    print(f"✓ Сохранённые запросы: {user.list_queries()}")
    
    print("\n📈 Шаг 6: Основные статистики")
    stats = Statistics(data)
    
    median = stats.median_size()
    print(f"   📏 Медиана размера: {median:,}")
    
    most_starred = stats.most_starred()
    print(f"   🌟 Самый популярный: {most_starred['name']} ({most_starred['stars']:,} звёзд)")
    
    no_lang = stats.repos_without_language()
    print(f"   ❓ Без языка: {len(no_lang)} репозиториев")
    
    top_commits = stats.top_commits(3)
    print(f"   💻 Топ-3 по коммитам:")
    for i, repo in enumerate(top_commits, 1):
        print(f"      {i}. {repo['name']} - {repo['commits']:,} коммитов")
    
    print("\n💿 Шаг 7: Сохранение результатов")
    stats.get_all_stats()
    stats.save_to_json('demo_stats.json')
    print(f"✓ Статистики сохранены в demo_stats.json")
    
    print("\n" + "=" * 60)
    print("✅ Готово! Проверьте файлы:")
    print("   • demo_stats.json - статистики")
    print("   • main.py - больше примеров")
    print("   • examples.py - расширенные примеры")
    print("   • USAGE_GUIDE.md - полная документация")
    print("=" * 60)


if __name__ == '__main__':
    quick_demo()
