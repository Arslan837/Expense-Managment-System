from expense_operations import validate_record
def count_expense(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
        
    if not validate_record(data):
        return 'Invalid record found in data'
    expense_count = 0
    for expense in data:
        expense_count += 1
    return expense_count

def calculate_total(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
        
    if not validate_record(data):
        return 'Invalid record found in data'
    total_amount = 0
    for expense in data:
        total_amount += expense['amount']
    return total_amount

def highest_expense(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'

    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return 'No expense records was found'
    top_expense = []
    totals = category_total(data)
    highest_amount = max(totals.values())
    for key,value in totals.items():
        if value == highest_amount:
            top_expense.append(key)

    return top_expense,highest_amount

def category_count(data,category):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
        
    if not validate_record(data):
        return 'Invalid record found in data'
    total_count = 0
    for expense in data:
        
        if expense['category'].lower() == category.lower():
            total_count += 1
    return total_count

def get_categories(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
        
    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return []
    categories = []
    for expense in data:
        if expense['category'] not in categories:
            categories.append(expense['category'])
    return categories


def category_report(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
        
    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return {}
    report = {}
    unique_categories = get_categories(data)
    for category in unique_categories:
        report[category] = category_count(data,category)
    return report 

def category_total(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'

    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return {}
    
    report = {}
    for expense in data:
        category = expense['category']
        amount = expense['amount']
        if category not in report:
            report[category] = amount
        else:
            report[category] = report[category] + amount
    return report



    

def generate_report(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
    
    if not validate_record(data):
        return 'Invalid record found in data'
    
    if not data:
        return 'No expense records was found'
    expense_count = count_expense(data)
    total_amount = calculate_total(data)
    top_expense,highest_amount = highest_expense(data)
    top_expense_text = ', '.join(top_expense)
    category_counts = category_report(data)
    category_totals = category_total(data)
    sorted_categories = sorted(category_totals.items(),key = lambda x:x[1],reverse = True)
    category_lines = []
    for category,total in sorted_categories:
        count = category_counts[category]
        record_word = 'record' if count == 1 else 'records'
        category_lines.append(f'{category}: {count} {record_word} | Total: {total}')
    category_text = '\n'.join(category_lines)
    report = f'''EXPENSE TRACKER REPORT
======================
Total Records: {expense_count}
Total Spending: {total_amount}
Highest Spending Category: {top_expense_text} ({highest_amount})
{category_text}'''
    return report





