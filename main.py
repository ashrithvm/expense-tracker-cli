import argparse
import datetime
import json
import os.path
import calendar
import sqlite3
from contextlib import closing

DB_FILE="expenses.db"

def get_db_connection():
    conn=sqlite3.connect(DB_FILE)
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    with closing(get_db_connection()) as conn:
        with conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS expenses (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT NOT NULL,
                    description TEXT NOT NULL,
                    amount REAL NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.execute('CREATE INDEX IF NOT EXISTS idx_date ON expenses(date)')

def add_expense(description, amount):
    with closing(get_db_connection()) as conn:
        with conn:
            date=datetime.date.today().strftime('%Y-%m-%d')
            conn.execute(
                'INSERT INTO expenses (date,description,amount) VALUES (?,?,?)',(date,description,amount)
            )
    print(f"Expense added successfully: {description} - ${amount:.2f}")
def list_expenses():
    with closing(get_db_connection()) as conn:
        cursor=conn.execute('SELECT id,date,description,amount FROM expenses ORDER BY date DESC')
        expenses=cursor.fetchall()
    if not expenses:
        print("No expenses found")
        return

    print(f"{'ID':<5}{'Date':<12}{'Description':<30}{'Amount':<10}")
    print("-" * 57)
    for expense in expenses:
        print(f"{expense['id']:<5}{expense['date']:<12}{expense['description']:<30}${expense['amount']:<9.2f}")

def get_summary(month=None):
    with closing(get_db_connection()) as conn:
        if not month:
            cursor=conn.execute('SELECT SUM(amount) as total FROM expenses')
            result=cursor.fetchone()
            total=result['total'] if result['total'] else 0
            print(f"Total expenses: ${total:.2f}")
        else:
            year=datetime.date.today().year
            cursor=conn.execute('''
                SELECT SUM(amount) as total FROM expenses
                WHERE CAST(SUBSTR(date,6,2) AS INTEGER = ?
                AND CAST(SUBSTR(date,1,4) AS INTEGER = ?
            ''', (month,year))
            result=cursor.fetchone()
            total=result['total'] if result['total'] else 0
            print(f"Total expenses for {calendar.month_name[month]} {year}: ${total:.2f}")
def delete_expense(id):
    with closing(get_db_connection()) as conn:
        with conn:
            cursor=conn.execute('DELETE FROM expenses WHERE id=? RETURNING id', (id,))
            deleted=cursor.fetchone()
        if deleted:
            print(f"Expense with ID {id} deleted successfully.")
        else:
            print(f"No expense found with ID {id}.")

def main():
    init_db()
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