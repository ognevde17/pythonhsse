from difflib import get_close_matches


class DataQuery:
    
    def __init__(self, data, headers):
        self.original_data = data
        self.headers = headers
        self.operations = []
        self.result = None
    
    def select(self, fields):
        self._validate_fields(fields)
        self.operations.append(('select', fields))
        return self
    
    def sort(self, field, reverse=False):
        self._validate_fields([field])
        self.operations.append(('sort', field, reverse))
        return self
    
    def group_by(self, field):
        self._validate_fields([field])
        self.operations.append(('group_by', field))
        return self
    
    def filter(self, field, condition):
        self._validate_fields([field])
        self.operations.append(('filter', field, condition))
        return self
    
    def execute(self):
        optimized_ops = self._optimize_operations()
        
        self.result = [row.copy() for row in self.original_data]
        
        for operation in optimized_ops:
            if operation[0] == 'filter':
                self._apply_filter(operation[1], operation[2])
            elif operation[0] == 'sort':
                self._apply_sort(operation[1], operation[2])
            elif operation[0] == 'group_by':
                self._apply_group_by(operation[1])
            elif operation[0] == 'select':
                self._apply_select(operation[1])
        
        return self.result
    
    def _optimize_operations(self):
        filters = [op for op in self.operations if op[0] == 'filter']
        sorts = [op for op in self.operations if op[0] == 'sort']
        groups = [op for op in self.operations if op[0] == 'group_by']
        selects = [op for op in self.operations if op[0] == 'select']
        
        return filters + sorts + groups + selects
    
    def _apply_filter(self, field, condition):
        self.result = [row for row in self.result if condition(row.get(field))]
    
    def _apply_sort(self, field, reverse):
        self.result.sort(
            key=lambda x: (x.get(field) is None, x.get(field) or 0),
            reverse=reverse
        )
    
    def _apply_group_by(self, field):
        groups = {}
        for row in self.result:
            key = row.get(field, 'None')
            if key not in groups:
                groups[key] = []
            groups[key].append(row)
        self.result = groups
    
    def _apply_select(self, fields):
        if isinstance(self.result, dict):
            new_result = {}
            for key, rows in self.result.items():
                new_result[key] = [
                    {field: row.get(field) for field in fields}
                    for row in rows
                ]
            self.result = new_result
        else:
            self.result = [
                {field: row.get(field) for field in fields}
                for row in self.result
            ]
    
    def _validate_fields(self, fields):
        invalid_fields = [f for f in fields if f not in self.headers]
        
        if invalid_fields:
            suggestions = []
            for field in invalid_fields:
                matches = get_close_matches(field, self.headers, n=3, cutoff=0.6)
                if matches:
                    suggestions.append(f"'{field}' -> возможно вы имели в виду: {', '.join(matches)}")
                else:
                    suggestions.append(f"'{field}' -> не найдено похожих полей")
            
            error_msg = f"Ошибка: несуществующие поля: {', '.join(invalid_fields)}\n"
            error_msg += "Доступные поля: " + ", ".join(self.headers) + "\n"
            error_msg += "Предложения:\n" + "\n".join(suggestions)
            
            raise ValueError(error_msg)
    
    def reset(self):
        self.operations = []
        self.result = None
        return self
