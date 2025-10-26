from csv_reader import CSVReader
from data_query import DataQuery
from user import User
from statistics import Statistics


def example_complex_queries():
    print("\n" + "="*70)
    print("ПРИМЕРЫ СЛОЖНЫХ ЗАПРОСОВ")
    print("="*70)
    
    reader = CSVReader('repositories.csv')
    data = reader.read()
    headers = reader.get_headers()
    
    print("\n1. JavaScript репозитории с > 50000 звёзд:")
    query = DataQuery(data, headers)
    result = (query
              .filter('language', lambda x: x == 'JavaScript')
              .filter('stars', lambda x: x and x > 50000)
              .sort('stars', reverse=True)
              .select(['name', 'stars', 'commits'])
              .execute())
    
    for repo in result:
        print(f"   {repo['name']}: {repo['stars']} звёзд, {repo['commits']} коммитов")
    
    print("\n2. Python репозитории, сгруппированные по категориям:")
    query = DataQuery(data, headers)
    python_repos = (query
                    .filter('language', lambda x: x == 'Python')
                    .select(['name', 'size', 'stars'])
                    .execute())
    
    small = [r for r in python_repos if (r['size'] or 0) < 10000]
    medium = [r for r in python_repos if 10000 <= (r['size'] or 0) < 50000]
    large = [r for r in python_repos if (r['size'] or 0) >= 50000]
    
    print(f"   Маленькие (< 10K): {len(small)} репозиториев")
    print(f"   Средние (10K-50K): {len(medium)} репозиториев")
    print(f"   Большие (>= 50K): {len(large)} репозиториев")
    
    print("\n3. Репозитории с лучшим соотношением звёзд/размер:")
    query = DataQuery(data, headers)
    all_repos = query.execute()
    
    repos_with_ratio = []
    for repo in all_repos:
        if repo.get('size') and repo.get('stars') and repo['size'] > 0:
            ratio = repo['stars'] / repo['size']
            repos_with_ratio.append({
                'name': repo['name'],
                'ratio': ratio,
                'stars': repo['stars'],
                'size': repo['size']
            })
    
    repos_with_ratio.sort(key=lambda x: x['ratio'], reverse=True)
    
    for i, repo in enumerate(repos_with_ratio[:5], 1):
        print(f"   {i}. {repo['name']}: {repo['ratio']:.2f} (звёзд: {repo['stars']}, размер: {repo['size']})")


def example_user_profiles():
    print("\n" + "="*70)
    print("РАБОТА С ПРОФИЛЯМИ ПОЛЬЗОВАТЕЛЕЙ")
    print("="*70)
    
    reader = CSVReader('repositories.csv')
    data = reader.read()
    headers = reader.get_headers()
    
    user1 = User("Алиса")
    user2 = User("Боб")
    
    print("\nПрофиль Алисы: Python энтузиаст")
    query1 = DataQuery(data, headers)
    query1.filter('language', lambda x: x == 'Python').sort('stars', reverse=True)
    user1.save_query('python_top', query1)
    
    query2 = DataQuery(data, headers)
    query2.filter('language', lambda x: x == 'Python').sort('size', reverse=True)
    user1.save_query('python_largest', query2)
    
    print(f"Сохранённые запросы Алисы: {user1.list_queries()}")
    
    print("\nПрофиль Боба: JavaScript разработчик")
    query3 = DataQuery(data, headers)
    query3.filter('language', lambda x: x == 'JavaScript').sort('stars', reverse=True)
    user2.save_query('js_popular', query3)
    
    query4 = DataQuery(data, headers)
    query4.filter('language', lambda x: x == 'JavaScript').sort('commits', reverse=True)
    user2.save_query('js_active', query4)
    
    print(f"Сохранённые запросы Боба: {user2.list_queries()}")
    
    print("\nАлиса выполняет запрос 'python_top':")
    new_query = DataQuery(data, headers)
    user1.apply_saved_query('python_top', new_query)
    result = new_query.execute()
    for i, repo in enumerate(result[:3], 1):
        print(f"   {i}. {repo['name']} - {repo['stars']} звёзд")
    
    print("\nБоб выполняет запрос 'js_active':")
    new_query2 = DataQuery(data, headers)
    user2.apply_saved_query('js_active', new_query2)
    result2 = new_query2.execute()
    for i, repo in enumerate(result2[:3], 1):
        print(f"   {i}. {repo['name']} - {repo['commits']} коммитов")


def example_custom_statistics():
    print("\n" + "="*70)
    print("ПОЛЬЗОВАТЕЛЬСКИЕ СТАТИСТИКИ")
    print("="*70)
    
    reader = CSVReader('repositories.csv')
    data = reader.read()
    
    stats = Statistics(data)
    
    print("\n1. Репозитории с наибольшим числом форков:")
    sorted_by_forks = sorted(data, key=lambda x: x.get('forks') or 0, reverse=True)
    for i, repo in enumerate(sorted_by_forks[:5], 1):
        print(f"   {i}. {repo['name']}: {repo['forks']} форков")
    
    print("\n2. Репозитории с высоким соотношением форков/звёзд (активное сообщество):")
    repos_with_fork_ratio = []
    for repo in data:
        if repo.get('stars') and repo.get('forks') and repo['stars'] > 10000:
            ratio = repo['forks'] / repo['stars']
            repos_with_fork_ratio.append({
                'name': repo['name'],
                'ratio': ratio,
                'forks': repo['forks'],
                'stars': repo['stars']
            })
    
    repos_with_fork_ratio.sort(key=lambda x: x['ratio'], reverse=True)
    for i, repo in enumerate(repos_with_fork_ratio[:5], 1):
        print(f"   {i}. {repo['name']}: {repo['ratio']:.2%} (форки: {repo['forks']}, звёзды: {repo['stars']})")
    
    print("\n3. Самые активно разрабатываемые репозитории (коммиты/размер):")
    active_repos = []
    for repo in data:
        if repo.get('size') and repo.get('commits') and repo['size'] > 1000:
            activity = repo['commits'] / repo['size']
            active_repos.append({
                'name': repo['name'],
                'activity': activity,
                'commits': repo['commits'],
                'size': repo['size']
            })
    
    active_repos.sort(key=lambda x: x['activity'], reverse=True)
    for i, repo in enumerate(active_repos[:5], 1):
        print(f"   {i}. {repo['name']}: {repo['activity']:.2f} коммитов/КБ")
    
    print("\n4. Общая статистика:")
    totals = stats.total_forks_and_stars()
    print(f"   Всего звёзд: {totals['total_stars']:,}")
    print(f"   Всего форков: {totals['total_forks']:,}")
    print(f"   Средний размер: {sum(r.get('size') or 0 for r in data) / len(data):.0f}")


def example_error_handling():
    print("\n" + "="*70)
    print("ОБРАБОТКА ОШИБОК")
    print("="*70)
    
    reader = CSVReader('repositories.csv')
    data = reader.read()
    headers = reader.get_headers()
    
    print("\n1. Попытка сортировки по несуществующему полю 'popularity':")
    try:
        query = DataQuery(data, headers)
        query.sort('popularity').execute()
    except ValueError as e:
        print(f"   Ошибка: {str(e).split(chr(10))[0]}")
        print(f"   {str(e).split(chr(10))[2]}")
    
    print("\n2. Опечатка в имени поля 'comits' (правильно: 'commits'):")
    try:
        query = DataQuery(data, headers)
        query.select(['name', 'comits']).execute()
    except ValueError as e:
        error_lines = str(e).split('\n')
        print(f"   {error_lines[0]}")
        for line in error_lines[2:]:
            if line:
                print(f"   {line}")
    
    print("\n3. Несколько несуществующих полей:")
    try:
        query = DataQuery(data, headers)
        query.select(['name', 'likes', 'followers']).execute()
    except ValueError as e:
        error_lines = str(e).split('\n')
        for line in error_lines[:3]:
            print(f"   {line}")


if __name__ == '__main__':
    example_complex_queries()
    example_user_profiles()
    example_custom_statistics()
    example_error_handling()
    
    print("\n" + "="*70)
    print("ВСЕ ПРИМЕРЫ ВЫПОЛНЕНЫ!")
    print("="*70)
