from .row import Row

class JoinedTable:
    #Клас для INNER JOIN двох таблиць
    def __init__(self, left_table, right_table, left_column, right_column):
        self.left_table = left_table
        self.right_table = right_table
        self.left_column = left_column
        self.right_column = right_column
        self.rows = self._perform_join()
    
    def _perform_join(self):
        #Виконує INNER JOIN
        joined_rows = []
        
        for left_row in self.left_table.rows:
            left_value = left_row[self.left_column]
            
            for right_row in self.right_table.rows:
                right_value = right_row[self.right_column]
                
                if left_value == right_value:
                    # Об'єднуємо дані з обох таблиць
                    joined_data = {}
                    joined_data.update({f"left_{k}": v for k, v in left_row.data.items()})
                    joined_data.update({f"right_{k}": v for k, v in right_row.data.items()})
                    
                    joined_row = Row(joined_data)
                    joined_row.id = f"{left_row.id}_{right_row.id}"
                    joined_rows.append(joined_row)
        
        return joined_rows
    
    def __iter__(self):
        return iter(self.rows)