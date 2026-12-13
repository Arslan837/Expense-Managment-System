from expense_operations import (
    validate_expense,
    add_expense,
    update_expense,
    delete_expense,
    search_expense,
    view_expense)

from expense_reports import (
    category_total,
    highest_expense,
    generate_report,
    get_categories,
    category_count,
    count_expense,
    calculate_total,)

from expense_storage import save_expenses,load_expenses

import json
import pytest

def test_valid_expense():
    assert validate_expense(60) == True

def test_negative_expense():
    assert validate_expense(-20) == False 

def test_zero_expense():
    assert validate_expense(0) == False

def test_boolean_expense():
    assert validate_expense(True)  == False

@pytest.mark.parametrize('amount',[50.555,-100,0,'10',True,None])
def test_ivalid_expense(amount):
    assert validate_expense(amount) == False

@pytest.mark.parametrize('amount',[1,50,99.99,10000])
def test_valids_expense(amount):
    assert validate_expense(amount) == True


def test_add_expense():
    data = []
    result = add_expense(data,'Food',50)

    assert result == 'Expense Added Successfully'
    assert len(data) == 1
    assert data[0] == {'category':'Food','amount':50} 

def test_add_expnense_invalid_amount():
    data = []

    result = add_expense(data,'Food',-50)

    assert result == 'Invalid expense amount'
    assert len(data) == 0

def test_add_expnense_empty_category():
    data = []

    result = add_expense(data,'  ',-50)

    assert result == 'category cannot be empty'
    assert len(data) == 0


def test_add_expnense_invalid_category_type():
    data = []

    result = add_expense(data,None,-50)

    assert result == 'Category must be string/text'
    assert len(data) == 0


def test_add_expense_with_invalid_existing_record():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': '', 'amount': 100}
    ]

    result = add_expense(data, 'Transport', 20)

    assert result == 'Invalid record found in data'
    assert len(data) == 2


def test_add_expense_with_valid_existing_record():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    result = add_expense(data, 'Shopping', 100)

    assert result == 'Expense Added Successfully'
    assert len(data) == 3
    assert data[2] == {'category':'Shopping','amount':100}


def test_update_expense():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    result = update_expense(data,'Food',50,70)
    assert result == 'Expense updated Successfully'
    assert data[0]['amount'] == 70
    assert data[1]['amount'] == 20 

def update_expense_no_match():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = update_expense(data,'Shopping',100,150)
    assert result == 'No match found'
    assert data[0]['amount'] == 50

def test_update_expense_invalid_new_amount():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = update_expense(data,'Food',50,-100)
    assert result == 'Invalid amount'
    assert data[0]['amount'] == 50

def test_update_expense_case_insensitive():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = update_expense(data, 'food', 50, 75)

    assert result == 'Expense updated Successfully'
    assert data[0]['amount'] == 75

def test_update_expense_invalid_old_amount():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = update_expense(data, 'Food', -50, 75)

    assert result == 'Invalid amount'
    assert data[0]['amount'] == 50


def test_delete_expense():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    result = delete_expense(data, 'Food', 50)

    assert result == 'Expense removed successfully'
    assert len(data) == 1
    assert data[0] == {'category': 'Transport', 'amount': 20}

def test_delete_expense_no_match():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = delete_expense(data, 'Shopping', 100)

    assert result == 'No match found'
    assert len(data) == 1
    assert data[0]['category'] == 'Food'


def test_delete_expense_invalid_amount():
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = delete_expense(data, 'Food', -50)

    assert result == 'Invalid amount'
    assert len(data) == 1

def test_search_expense(capsys):
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Food', 'amount': 30}
    ]

    search_expense(data, 'Food')

    captured = capsys.readouterr()

    assert 'Food' in captured.out
    assert '50' in captured.out
    assert '30' in captured.out
    assert 'Transport' not in captured.out

def test_search_expense_no_match(capsys):
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    result = search_expense(data, 'Shopping')



    assert result == 'No Match found'

def test_search_expense_case_insensitive(capsys):
    data = [
        {'category': 'Food', 'amount': 50}
    ]

    search_expense(data, 'food')

    captured = capsys.readouterr()

    assert 'Food' in captured.out
    assert '50' in captured.out

def test_view_expense(capsys):
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    view_expense(data)

    captured = capsys.readouterr()
    assert 'Food' in captured.out
    assert '50' in captured.out
    assert 'Transport' in captured.out
    assert '20' in captured.out

def test_view_expense_empty_list():
    data = []
    
    result = view_expense(data)

    assert result == 'No expense was found'

def test_category_total():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Food', 'amount': 30}
    ]

    result = category_total(data)

    assert result == {'Food':80,'Transport':20}

def test_category_total():
    data = []

    result = category_total(data)

    assert result == {}

def test_highest_expense():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Shopping', 'amount': 100},
        {'category': 'Food', 'amount': 30}
    ]

    result = highest_expense(data)
    assert result == (['Shopping'],100)

def test_highest_expense_two_category():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Shopping', 'amount': 100},
        {'category': 'Food', 'amount': 50}
    ]

    result = highest_expense(data)
    assert result == (['Food','Shopping'],100)

def test_generate_report():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Shopping', 'amount': 100},
        {'category': 'Food', 'amount': 30}
    ]

    result = generate_report(data)

    assert 'Total Records: 4' in result
    assert 'Total Spending: 200' in result
    assert 'Shopping' in result
    assert 'Food' in result
    assert 'Transport' in result

def test_generate_report_empty_list():
    data = []

    result = generate_report(data)

    assert result == 'No expense records was found'

def test_get_categories():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Food', 'amount': 30},
        {'category': 'Shopping', 'amount': 100}
    ]

    result = get_categories(data)

    assert result == ['Food','Transport','Shopping']

def test_get_categories_empty_list():
    data = []

    result = get_categories(data)

    assert result == []

def test_category_count():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Food', 'amount': 30},
        {'category': 'Shopping', 'amount': 100}
    ]

    result = category_count(data, 'Food')

    assert result == 2

def test_category_count_case_insensitive():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Food', 'amount': 30}
    ]

    result = category_count(data, 'food')

    assert result == 2

def test_count_expense():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Shopping', 'amount': 100}
    ]

    result = count_expense(data)

    assert result == 3

def test_count_expense():
    data = []

    result = count_expense(data)

    assert result == 0

def test_calculate_total():
    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20},
        {'category': 'Shopping', 'amount': 100}
    ]

    result = calculate_total(data)

    assert result == 170

def test_calculate_total_empty_data():
    data = []

    result = calculate_total(data)

    assert result == 0

def test_save_expenses(tmp_path,monkeypatch):
    file_path = tmp_path/'test_expense.json'
    monkeypatch.setattr('expense_storage.expense_file',file_path)

    data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    result = save_expenses(data)

    assert result == 'Expenses saved successfully'
    assert file_path.exists()
    assert json.loads(file_path.read_text()) == data


def test_save_expenses_invalid_data(tmp_path, monkeypatch):
    file_path = tmp_path / 'test_expenses.json'
    monkeypatch.setattr('expense_storage.expense_file', file_path)

    data = [lambda x: x]

    result = save_expenses(data)

    assert result == 'Invalid Data,it contains unsupported type'
    assert not file_path.exists()

def test_load_expenses(tmp_path,monkeypatch):
    file_path = tmp_path/'test_expense.json'
    monkeypatch.setattr('expense_storage.expense_file',file_path)

    expected_data = [
        {'category': 'Food', 'amount': 50},
        {'category': 'Transport', 'amount': 20}
    ]

    file_path.write_text(json.dumps(expected_data))

    expense,error = load_expenses()
    assert expense == expected_data
    assert error is None

def test_load_expenses_file_not_found(tmp_path, monkeypatch):
    file_path = tmp_path / 'missing.json'
    monkeypatch.setattr('expense_storage.expense_file', file_path)

    expense, error = load_expenses()

    assert expense == []
    assert error is None

def test_load_expenses_invalid_json(tmp_path, monkeypatch):
    file_path = tmp_path / 'invalid.json'
    monkeypatch.setattr('expense_storage.expense_file', file_path)

    file_path.write_text('{invalid json')

    expenses, error = load_expenses()

    assert expenses == []
    assert error == 'Error: Expense file contains invalid JSON.'


