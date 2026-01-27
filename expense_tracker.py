import json
from datetime import datetime


def curr_date():
    """Returns current date"""
    return datetime.now().strftime("%Y-%m-%d")


def new_id(data: dict) -> int:
    """Finds unused ID"""
    id = 1
    for id in range(1, 9999):
        if str(id) in data.keys():
            id += 1
        else:
            break
    return id


def data_from_file() -> dict:
    """Returns data from json file as dict"""
    try:
        with open("expenses.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = {}
    return data


def add_expense(description: str, amount: str) -> int | None:
    """Checks amount validity and returns None or id of added expense"""
    if amount is None or float(amount) < 0 or description is None:
        return None
    data = data_from_file()
    id = new_id(data)
    data[id] = {"description": description, "amount": amount, "date": curr_date()}
    with open("expenses.json", "w") as file:
        json.dump(data, file)
    return id


def list_expenses() -> str:
    """Returns all expenses as a string"""
    expense_list = f"{'ID':<4} {'Date':<10} {'Amount':<10} {'Description':<12}\n"
    data = data_from_file()
    for id in data.keys():
        expense_list += f"{id:<4} {data[id]['date']:<10} {data[id]['amount']:<10} {data[id]['description']:<12}\n"
    return expense_list


def summary(month: str) -> float:
    pass
