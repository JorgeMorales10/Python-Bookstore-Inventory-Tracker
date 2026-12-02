"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json


class BookInventory:
    """This is describing the class of Book Inventory which collects the books title, quantity, and the genre"""

    def __init__(self, action_input, book_title, quantity, genre):
        """This is defining the attributes of BookInventory showing what is necessary for validating a book"""
        self.action_input = action_input
        self.book_title = book_title
        self.quantity = quantity
        self.genre = genre

    def is_low_stock(self):
        """Defining what is low in stock and to know which attributes will help define it"""
        if self.quantity <= 20:
            return True, "We are running low and need restocking."
        else:
            return False, "We are good and no need for restocking."

def read_batch_file(filepath):
    """It opens a text file at the given path and returns a clean list of its lines strings."""
    with open(filepath) as file:
        return file.read().splitlines()

def validate_line(line):
    """This setup and helps clean every line splitting them up from each comma and trims extra spaces.
    This checks all ADD, REMOVE, and SEARCH through fields helping it read what is needed for each."""
    fields = []
    for part in line.split(","):
        fields.append(part.strip())
    action_input = fields[0].upper()

    if action_input == "ADD":
        if len(fields) != 4:
            return None
        try:
            quantity = int(fields[2])
        except ValueError:
            return None
        return (action_input, fields[1], quantity, fields[3])

    elif action_input == "REMOVE":
        if len(fields) != 3:
            return None
        try:
            quantity = int(fields[2])
        except ValueError:
            return None
        return(action_input, fields[1], quantity)

    elif action_input == "SEARCH":
        if len(fields) != 2 or not fields[1]:
            return None
        return (action_input, fields[1])

    return None

def process_transactions(lines):    
    """Validating and applying a list of batch transaction lines to an inventory dictionary, skipping invalid lines with a
    message and returning an updated inventory."""
    inventory = {}
    for line_num, line in enumerate(lines, start=1):
        result = validate_line(line)
        if result is None:
            print(f"Skipping line {line_num}: not enough for '{book_title}'")
            continue

        command = result[0]
        if command == "ADD":
            _, book_title, quantity, genre = result
            if book_title in inventory:
                inventory[book_title].quantity += quantity
            else:
                inventory[book_title] = BookInventory(command, book_title, quantity, genre)
            continue

        elif command == "REMOVE":
            _, book_title, quantity = result
            if book_title not in inventory:
                print(f"{book_title}: {line_num}, needs restock")
            elif inventory[book_title].quantity < quantity:
                True, print(f"skipping line {line_num}: not enough for '{book_title}'")
            else:
                inventory[book_title].quantity -= quantity

        elif command == "SEARCH":
            _, book_title = result
            if book_title in inventory:
                print(f"{book_title}, {inventory[book_title].quantity}, {inventory[book_title].genre}")
            else:
                print(f"{book_title} is not found in the inventory")

    return inventory

def find_item(items, name):
    """Search items for a book matching names, ignoring case and extra whitespace.
    Return the matching BookInventory if found, if not it will return None. """
    for item in items.values():
        if item.book_title.strip().lower() == name.strip().lower():
            return item
    return None

def export_to_json(items, filepath="inventory.json"):
    """Serialize inventory items to a formatted JSON file at filepath"""
    serialized_items = [
        {
        "book_title": item.book_title,
        "quantity": item.quantity,
        "genre": item.genre
        }
        for item in items.values()
    ]
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(serialized_items, file, indent=2)

def print_summary(items):
    """This will print every item and will separate low-stock list grouped by category."""
    print("\n--- Inventory Summary ---")
    if not items:
        print("Inventory is empty")
        return
    for item in items.values():
        print(f"- {item.book_title}: {item.quantity}, {item.genre}")

    low_stock_items = [item for item in items.values() if item.is_low_stock()[0]]
    print("\n--- Low In Stock---")
    if not low_stock_items:
        print("No low-stock items.")
    else:
        for stock in low_stock_items:
            print(f"- {stock.book_title}: {stock.quantity} left ({stock.genre})")

lines = read_batch_file("../data/bookstore_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
