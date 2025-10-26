import json


class User:
    
    def __init__(self, name):
        self.name = name
        self.saved_queries = {}
    
    def save_query(self, query_name, query_obj):
        operations = []
        for op in query_obj.operations:
            if op[0] == 'filter':
                operations.append(('filter', op[1], None))
            else:
                operations.append(op)
        
        self.saved_queries[query_name] = {
            'operations': operations
        }
        print(f"Запрос '{query_name}' сохранён для пользователя {self.name}")
    
    def get_query(self, query_name):
        if query_name not in self.saved_queries:
            raise ValueError(f"Запрос '{query_name}' не найден. Доступные запросы: {', '.join(self.saved_queries.keys())}")
        return self.saved_queries[query_name]
    
    def list_queries(self):
        return list(self.saved_queries.keys())
    
    def apply_saved_query(self, query_name, query_obj):
        saved = self.get_query(query_name)
        query_obj.reset()
        
        for op in saved['operations']:
            if op[0] == 'select':
                query_obj.select(op[1])
            elif op[0] == 'sort':
                query_obj.sort(op[1], op[2])
            elif op[0] == 'group_by':
                query_obj.group_by(op[1])
        
        return query_obj
    
    def save_to_file(self, filepath='user_queries.json'):
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({
                'user': self.name,
                'queries': self.saved_queries
            }, f, indent=2, ensure_ascii=False)
        print(f"Запросы сохранены в файл: {filepath}")
    
    def load_from_file(self, filepath='user_queries.json'):
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            self.saved_queries = data['queries']
        print(f"Запросы загружены из файла: {filepath}")
