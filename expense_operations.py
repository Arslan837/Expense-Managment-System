def add_expense(data,category,amount):
    if not isinstance(data,list):
        return 'Invalid Data,Expected a list'
    if not validate_record(data):
        return 'Invalid record found in data'
    if not isinstance(category,str):
        return 'Category must be string/text'
    category = category.strip()
    if not category:
        return 'category cannot be empty'
    if not validate_expense(amount):
        return 'Invalid expense amount'
    
    data.append({'category':category,'amount':amount})
    return 'Expense Added Successfully'


def view_expense(data):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'

    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return 'No expense was found'
    for num,expense in enumerate(data,start=1):
        print(num,'Category :',expense['category'],'| Amount :',expense['amount'])


def search_expense(data,category):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'

    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return 'No data was found'
    if not isinstance(category,str):
        return 'Category must be string/text'
    if not category.strip():
        return 'No category was found'
    found = False
    for expense in data:
        if expense['category'].lower() == category.lower():
            print('Category:',expense['category'],'| Amount:',expense['amount'])
            found = True
    if not found:
        return 'No Match found'



def delete_expense(data,category,amount):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
    
    if not validate_record(data):
        return 'Invalid record found in data'
    
    if not data:
        return 'No data was found'
    if not isinstance(category,str):
        return 'Category must be string/text'
    if not category.strip():
        return 'No category was found'
    if isinstance(amount,bool) or not isinstance(amount,(int,float)):
        return 'Amount must be number'
    if amount <= 0:
        return 'Invalid amount'
    found = False
    for expense in data:
        if expense['category'].lower() == category.lower() and expense['amount'] == amount:
            data.remove(expense)
            found = True
            return 'Expense removed successfully'
    if not found:
        return 'No match found'


def update_expense(data,category,amount,new_amount):
    if not isinstance(data, list):
        return 'Invalid data: expected a list'
    if not validate_record(data):
        return 'Invalid record found in data'
    if not data:
        return 'No data was found'
    if not isinstance(category,str):
        return 'Category must be string/text'
    if not category.strip():
        return 'No category was found'
    if isinstance(amount,bool) or not isinstance(amount,(int,float)):
        return 'Amount must be number'
    if amount <= 0:
        return 'Invalid amount'
    if isinstance(new_amount,bool) or not isinstance(new_amount,(int,float)):
        return 'Amount must be number'
    if new_amount <= 0:
        return 'Invalid amount'

    found = False
    for expense in data:
        if expense['category'].lower() == category.lower() and expense['amount'] == amount:
            expense['amount'] = new_amount
            found = True
            return 'Expense updated Successfully'
    if not found:
        return 'No match found'  


def validate_expense(amount):
    if isinstance(amount,bool):
        return False
    if not isinstance(amount,(float,int)):
        return False
    if amount > 10000:
        return False
    if amount != round(amount,2):
        return False
    if amount <= 0:
        return False
    
    return True


def validate_record(data):
    if not isinstance(data,list):
        return False
    for record in data:
        if not isinstance(record,dict):
            return False
        if not {'category','amount'}.issubset(record.keys()):
            return False 
        if not isinstance(record['category'],str) or not record['category'].strip():
            return False
        if not validate_expense(record.get('amount')):
            return False

    return True
