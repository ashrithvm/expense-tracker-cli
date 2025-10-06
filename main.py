import argparse
import datetime
import json
import os.path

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
    print("ID\tDate\tDescription\tAmount")
    for expense in expenses:
        print(f"{expense['id']}\t{expense['date']}\t{expense['description']}\t{expense['amount']}")

def main():
    parser=argparse.ArgumentParser(description="a simple expense tracker")
    subparsers=parser.add_subparsers(dest='command', help='available commands', required=True)
    add_parser=subparsers.add_parser('add', help='Add an expense')
    add_parser.add_argument('-d','--description',help='expense description', required=True, type=str)
    add_parser.add_argument('-a','--amount',help='amount of expenditure', required=True, type=int)
    summary_parser=subparsers.add_parser('summary', help='Print summary of expenses')
    summary_parser.add_argument('-mth','--month',help='Month for which you want summary',type=int)
    delete_parser=subparsers.add_parser('delete',help='expense to delete')
    delete_parser.add_argument('-id','--id',help='id of expense to be deleted',required=True)
    list_parser=subparsers.add_parser('list',help='list of all expenses')

    args=parser.parse_args()

    if args.command=='add':
        add_expense(args.description,args.amount)
    elif args.command=='list':
        list_expenses()
    elif args.command=='summary':
        print("summary command")
    elif args.command=='delete':
        print('delete command')

if __name__=='__main__':
    main()