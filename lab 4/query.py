from .row import Row

class SimpleQuery:
    def __init__(self, table):
        self.table = table
        self.selected_columns = None
        self.filter_conditions = []
        self.sort_column = None
        self.sort_ascending = True
    
    def select(self, columns):
        self.selected_columns = columns
        return self
    
    def where(self, column, operator, value):
        self.filter_conditions.append((column, operator, value))
        return self
    
    def order_by(self, column, ascending=True):
        self.sort_column = column
        self.sort_ascending = ascending
        return self
    
    def execute(self):
        results = []
        
        # Фільтрація рядків
        filtered_rows = []
        for row in self.table.rows:
            matches_all = True
            for column, operator, value in self.filter_conditions:
                row_value = row[column]
                
                if operator == "=" and row_value != value:
                    matches_all = False
                    break
                elif operator == "!=" and row_value == value:
                    matches_all = False
                    break
                elif operator == ">" and not (row_value > value):
                    matches_all = False
                    break
                elif operator == "<" and not (row_value < value):
                    matches_all = False
                    break
                elif operator == ">=" and not (row_value >= value):
                    matches_all = False
                    break
                elif operator == "<=" and not (row_value <= value):
                    matches_all = False
                    break
            
            if matches_all:
                filtered_rows.append(row)
        
        if self.sort_column:
            filtered_rows.sort(
                key=lambda r: r[self.sort_column] if r[self.sort_column] is not None else "",
                reverse=not self.sort_ascending
            )
        
        for row in filtered_rows:
            if self.selected_columns:
                new_data = {col: row[col] for col in self.selected_columns if col in row.data}
                new_row = Row(new_data)
                new_row.id = row.id
                results.append(new_row)
            else:
                results.append(row)
        
        return results