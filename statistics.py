import csv
import json


class Statistics:
    
    def __init__(self, data):
        self.data = data
        self.stats = {}
    
    def median_size(self):
        sizes = [row['size'] for row in self.data if row.get('size') is not None]
        if not sizes:
            return None
        
        sizes.sort()
        n = len(sizes)
        
        if n % 2 == 0:
            median = (sizes[n//2 - 1] + sizes[n//2]) / 2
        else:
            median = sizes[n//2]
        
        self.stats['median_size'] = median
        return median
    
    def most_starred(self):
        if not self.data:
            return None
        
        max_repo = max(self.data, key=lambda x: x.get('stars') or 0)
        self.stats['most_starred'] = max_repo
        return max_repo
    
    def repos_without_language(self):
        repos = [row for row in self.data if row.get('language') is None or row.get('language') == '']
        self.stats['repos_without_language'] = repos
        return repos
    
    def top_commits(self, n=10):
        sorted_repos = sorted(
            self.data,
            key=lambda x: x.get('commits') or 0,
            reverse=True
        )
        top = sorted_repos[:n]
        self.stats['top_commits'] = top
        return top
    
    def language_distribution(self):
        distribution = {}
        for row in self.data:
            lang = row.get('language', 'Unknown')
            if lang is None or lang == '':
                lang = 'Unknown'
            distribution[lang] = distribution.get(lang, 0) + 1
        
        self.stats['language_distribution'] = distribution
        return distribution
    
    def average_stars_by_language(self):
        lang_stats = {}
        
        for row in self.data:
            lang = row.get('language', 'Unknown')
            if lang is None or lang == '':
                lang = 'Unknown'
            
            stars = row.get('stars') or 0
            
            if lang not in lang_stats:
                lang_stats[lang] = {'total': 0, 'count': 0}
            
            lang_stats[lang]['total'] += stars
            lang_stats[lang]['count'] += 1
        
        averages = {
            lang: stats['total'] / stats['count']
            for lang, stats in lang_stats.items()
        }
        
        self.stats['average_stars_by_language'] = averages
        return averages
    
    def total_forks_and_stars(self):
        total_forks = sum(row.get('forks') or 0 for row in self.data)
        total_stars = sum(row.get('stars') or 0 for row in self.data)
        
        result = {
            'total_forks': total_forks,
            'total_stars': total_stars
        }
        
        self.stats['totals'] = result
        return result
    
    def largest_repos(self, n=5):
        sorted_repos = sorted(
            self.data,
            key=lambda x: x.get('size') or 0,
            reverse=True
        )
        largest = sorted_repos[:n]
        self.stats['largest_repos'] = largest
        return largest
    
    def get_all_stats(self):
        self.median_size()
        self.most_starred()
        self.repos_without_language()
        self.top_commits()
        self.language_distribution()
        self.average_stars_by_language()
        self.total_forks_and_stars()
        self.largest_repos()
        
        return self.stats
    
    def save_to_csv(self, filepath='statistics.csv'):
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Статистика', 'Значение'])
            
            for key, value in self.stats.items():
                if isinstance(value, dict):
                    writer.writerow([key, ''])
                    for k, v in value.items():
                        writer.writerow([f'  {k}', v])
                elif isinstance(value, list):
                    writer.writerow([key, f'Количество: {len(value)}'])
                    if value and isinstance(value[0], dict):
                        for item in value[:5]:
                            writer.writerow(['  ' + str(item.get('name', 'N/A')), 
                                           f"Stars: {item.get('stars') or 0}, Commits: {item.get('commits') or 0}"])
                else:
                    writer.writerow([key, value])
        
        print(f"Статистики сохранены в CSV: {filepath}")
    
    def save_to_json(self, filepath='statistics.json'):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.stats, f, indent=2, ensure_ascii=False)
        
        print(f"Статистики сохранены в JSON: {filepath}")
