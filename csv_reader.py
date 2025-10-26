import csv


class CSVReader:
    
    def __init__(self, filepath):
        self.filepath = filepath
        self.data = []
        self.headers = []
    
    def read(self):
        with open(self.filepath, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            self.headers = next(csv_reader)
            
            self.data = []
            for row in csv_reader:
                row_dict = {}
                for i, header in enumerate(self.headers):
                    if i < len(row):
                        value = row[i]
                        if value.isdigit():
                            row_dict[header] = int(value)
                        elif value == '':
                            row_dict[header] = None
                        else:
                            row_dict[header] = value
                    else:
                        row_dict[header] = None
                self.data.append(row_dict)
        
        return self.data
    
    def get_headers(self):
        return self.headers
    
    def get_data(self):
        return self.data
