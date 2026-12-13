import json
from pathlib import Path

BASE_DIR = Path(__file__).parent
expense_file = BASE_DIR/'expenses.json'
def load_expenses():
    try:
        with open(expense_file,'r') as file:
            expenses = json.load(file)
            return expenses,None
    except FileNotFoundError:
        return [],None
    except json.JSONDecodeError:
        return [],'Error: Expense file contains invalid json'


def save_expenses(data):
    temp_file = expense_file.with_name('expenses_temp.json')
    try:
        with open(temp_file,'w') as file:
            json.dump(data,file)
        temp_file.replace(expense_file)
        return 'Expenses saved successfully'
    except (OSError,TypeError) as error:
        if temp_file.exists():
                temp_file.unlink()
        if isinstance(error,OSError):
            return 'File cannot be accessed or written due to OSError'
        elif isinstance(error,TypeError):
            return  'Invalid Data,it contains unsupported type'