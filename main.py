import argparse

def main():
    parser=argparse.ArgumentParser(description="a simple expense tracker")
    subparsers=parser.add_subparsers(dest='command', help='available commands', required=True)
    add_parser=subparsers.add_parser('add', help='Add an expense')
    add_parser.add_argument('-d','--description',help='expense description', required=True, type=str)
    add_parser.add_argument('-a','--amount',help='amount of expenditure', required=True, type=int)
    summary_parser=subparsers.add_parser('summary', help='Print summary of expenses')
    summary_parser.add_argument('-mth','--month',help='Month for which you want summary')
    delete_parser=subparsers.add_parser('delete',help='expense to delete')
    delete_parser.add_argument('-id','--id',help='id of expense to be deleted',required=True)
    list_parser=subparsers.add_parser('list',help='list of all expenses')

    args=parser.parse_args()

    if args.command=='add':
        print('add command')
        print(args.description)
        print(args.amount)
    elif args.command=='list':
        print('list command')
    elif args.command=='summary':
        print('summary command')
    elif args.command=='delete':
        print('delete command')

if __name__=='__main__':
    main()