import expense_tracker as et
import argparse

COMMAND = ["add", "list", "summary", "delete"]


def add_et(args):
    description = args.description
    amount = args.amount
    expense_added = et.add_expense(description, amount)
    if expense_added is None:
        print("Amount or description is not valid!")
        raise SystemExit(1)
    id = expense_added
    print(f"Expense added successfully (ID:{id})")
    raise SystemExit(0)


def list_et(args):
    expense_list = et.list_expenses()
    print(expense_list)
    raise SystemExit(0)


def summary_et(args):
    month = args.month
    expense = et.summary(month)
    print(f"Total expense: ${expense}")


def delete_et(args):
    id = args.id
    deleted = et.delete(id)
    if deleted:
        print("Expense deleted successfully")
        raise SystemExit(0)
    else:
        print(f"Expense (ID:{id}) does not exist")
        raise SystemExit(1)


def main():
    global_parser = argparse.ArgumentParser(prog="expense_tracker")
    subparsers = global_parser.add_subparsers(title="subcommands")

    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("-d", "--description")
    add_parser.add_argument("-a", "--amount")
    add_parser.set_defaults(func=add_et)

    list_parser = subparsers.add_parser("list")
    list_parser.set_defaults(func=list_et)

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("-m", "--month")
    summary_parser.set_defaults(func=summary_et)

    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("-i", "--id")
    delete_parser.set_defaults(func=delete_et)

    args = global_parser.parse_args()

    args.func(args)


if __name__ == "__main__":
    main()
