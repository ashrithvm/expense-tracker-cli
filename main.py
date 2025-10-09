import argparse
import datetime
import json
import os.path
import calendar

EXPENSES_FILE="expenses.json"
def get_expenses():
    if not os.path.exists(EXPENSES_FILE):
        return []
    with open(EXPENSES_FILE, 'r') as f:
        content=f.read()
        if not content:
            return []
        return json.loads(content)

def generate_id(expenses):
    if not expenses:
        return 1
    return max(expense['id'] for expense in expenses)+1

def save_expenses(expenses):
    with open(EXPENSES_FILE,'w') as f:
        json.dump(expenses,f,indent=4)

def add_expense(description, amount):
    expenses=get_expenses()
    new_id=generate_id(expenses)
    date=datetime.datetime.today()
    new_expense={
        'id':new_id,
        'date':date.strftime('%Y-%m-%d'),
        'description':description,
        'amount':amount
    }
    expenses.append(new_expense)
    save_expenses(expenses)

def list_expenses():
    expenses=get_expenses()
    print(f"{'ID':<5}{'Date':<12}{'Description':<30}{'Amount':<10}")
    for expense in expenses:
        print(f"{expense['id']:<5}{expense['date']:<12}{expense['description']:<30}{expense['amount']:<10}")

def get_summary(month=None):
    expenses=get_expenses()
    if not month:
        amount=sum([expense['amount'] for expense in expenses])
        print(f"Total expenses: {amount}")
    else:
        amount=sum([expense['amount'] for expense in expenses if int(expense['date'][5:7])==month])
        print(f"Total expenses for {calendar.month_name[month]}: {amount}")

def delete_expense(id):
    expenses=get_expenses()
    expenses=[expense for expense in expenses if expense['id']!=id]
    save_expenses(expenses)
    print("Expense deleted.")

def main():
    parser=argparse.ArgumentParser(description="a simple expense tracker")
    subparsers=parser.add_subparsers(dest='command', help='available commands', required=True)
    add_parser=subparsers.add_parser('add', help='Add an expense')
    add_parser.add_argument('-d','--description',help='expense description', required=True, type=str)
    add_parser.add_argument('-a','--amount',help='amount of expenditure', required=True, type=float)
    summary_parser=subparsers.add_parser('summary', help='Print summary of expenses')
    summary_parser.add_argument('-m','--month',help='Month for which you want summary',type=int)
    delete_parser=subparsers.add_parser('delete',help='expense to delete')
    delete_parser.add_argument('-i','--id',help='id of expense to be deleted',required=True,type=int)
    list_parser=subparsers.add_parser('list',help='list of all expenses')

    args=parser.parse_args()

    if args.command=='add':
        add_expense(args.description,args.amount)
    elif args.command=='list':
        list_expenses()
    elif args.command=='summary':
        get_summary(args.month)
    elif args.command=='delete':
        delete_expense(args.id)

if __name__=='__main__':
    main()