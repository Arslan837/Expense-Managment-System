from expense_operations import (
    add_expense,
    view_expense,
    search_expense,
    update_expense,
    validate_record,
    validate_expense,
    delete_expense)

from expense_reports import (
    count_expense,
    calculate_total,
    highest_expense,
    category_count,
    get_categories,
    category_report,
    category_total,
    generate_report
)

from expense_storage import load_expenses, save_expenses

print('==============Expenses Managment System Application================')
def run_expense_app():
    expenses,error = load_expenses()
    if error:
        print(error)
        return
    else:
        while True:
            print(f''' ========== EXPENSE MANAGEMENT ==========
1. Add Expense
2. View Expenses
3. Search Expense
4. Update Expense
5. Delete Expense
6. Generate Report
7. Exit
========================================
''')
            try:
                choice = int(input('Choose an option between 1-7:'))
            except ValueError:
                print('Invalid choice,please choose a number between 1-7')
                continue
            if choice == 1:
                try:
                    result = add_expense(expenses,input('Type your category:'),float(input('Type your amount:')))
                    print(result)
                    if result == 'Expense Added Succesfully':
                        save_result = save_expenses(expenses)
                        print(save_result)
                except ValueError:
                    print('Invalid Input,type a number')
                    continue
            elif choice == 2:
                view_expense(expenses)
            elif choice == 3:
                search_expense(expenses,input('Type your category:'))
            elif choice == 4:
                try:
                    result = update_expense(expenses,category= input('Type your category:'),
                            amount = float(input('Type your amount')),
                            new_amount = float(input('Type your new amount')))
                    print(result)
                    if result == 'Expense upated Successfully':
                        save_result = save_expenses(expenses)
                        print(save_result)
                except ValueError:
                    print('Ivalid input,type a number')
                    continue
            elif choice == 5:
                try:
                    result = delete_expense(expenses,input('Type your category:'),float(input('Type your amount')))
                    print(result)
                    if result == 'Expense removed successfully':
                        save_result = save_expenses(expenses)
                        print(save_result)
                except ValueError:
                    print('Invalid Input,type a number')
                    continue
            elif choice == 6:
                print(generate_report(expenses))
            elif choice == 7:
                print('Program Exited')
                break
            else:
                print('Invalid option')


if __name__ == '__main__':
    run_expense_app()

