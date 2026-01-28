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


def write_to_file(data: dict):
    """Writes input data to file"""
    with open("expenses.json", "w") as file:
        json.dump(data, file)


def add_expense(description: str, amount: str) -> int | None:
    """Checks amount validity and returns None or id of added expense"""
    try:
        amount_f = float(amount)
    except ValueError:
        return None
    if amount_f < 0 or description is None:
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


def summary(month: None | str) -> float:
    """Returns str summarizing expense amount, optionally of a particular month"""
    data = data_from_file()
    expense = 0
    if month is None:
        for id in data.keys():
            expense += float(data[id]["amount"])
    else:
        date = curr_date()
        year_month = date[:5] + f"{int(month):02}"
        for id in data.keys():
            if data[id]["date"][:7] == year_month:
                expense += float(data[id]["amount"])
    return expense


def delete(id: str) -> bool:
    """Deletes expense with input id"""
    data = data_from_file()
    if id in data.keys():
        del data[id]
        write_to_file(data)
        return True
    else:
        return False
