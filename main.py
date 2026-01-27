import expense_tracker as et
import argparse

COMMAND = ["add", "list", "summary", "delete"]


def main():
    parser = argparse.ArgumentParser(prog="./expense_tracker")
    parser.add_argument("command")
    parser.add_argument("-d", "--description")
    parser.add_argument("-i", "--id")
    parser.add_argument("-a", "--amount")
    parser.add_argument("-m", "--month")
    args = parser.parse_args()
    print(args.command, args.description, args.id, args.amount, args.month)
    if args.command not in COMMAND:
        print("Wrong command!")
        SystemExit(1)
    if args.command == "add":
        expense_id = et.add_expense(args.description, args.amount)
        if expense_id is not None:
            print(f"Expense added successfully ID:{expense_id}")
            SystemExit(0)
        else:
            print("Missing valid amount or description!")
            SystemExit(1)
    if args.command == "list":
        print(et.list_expenses())
        SystemExit(0)


if __name__ == "__main__":
    main()
