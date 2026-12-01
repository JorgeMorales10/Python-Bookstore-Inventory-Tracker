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
    """
    TODO: rename this class to something that fits your scenario, and
    write a real docstring. What does one of these represent? At minimum
    you'll need a name and a quantity. Add what your stakeholder asked
    for, not more and not less.
    """

    def __init__(self, action_input, book_title, quantity, genre):
        """This is defining the attributes of BookInventory showing what is necessary for validating a book"""
        self.action_input = action_input
        self.book_title = book_title
        self.quantity = quantity
        self.genre = genre
        # TODO: add your own parameters (self, plus each attribute you're
        # tracking) and store each one as self.whatever = whatever.
        pass

    def is_low_stock(self):
        """Defining what is low in stock and to know which attributes will help define it"""
        if self.quantity <= 9:
            return True, "We are running low and need restocking."
        else:
            return False, "We are good and no need for restocking."
        """TODO: write your own docstring."""
        # TODO: return True or False. Your stakeholder didn't say what
        # "low" means, so decide, and write down the assumption in
        # REFLECTION.md's "Assumptions" section.
        pass

#item1 = BookInventory("Hunger games", 50 , "Action")
#item2 = BookInventory("Maze Runner", 7, "Action")
#print(item1.is_low_stock())
#print(item2.is_low_stock())

def read_batch_file(filepath):
    with open(filepath) as file:
        return file.read().splitlines()
    """
    Read the batch file at `filepath` and return a list of its lines
    (strings), unchanged. Deciding whether a line is usable happens in
    validate_line(), not here. Use this docstring as the model for the
    ones you write below: what the function does, what it takes, and what
    it returns.
    """
    # TODO: implement
    pass


def validate_line(line):
    """This setup and helps clean every line splitting them up from each comma and trims extra spaces"""
    fields = []
    for part in line.split(","):
        fields.append(part.strip())
    action_input = fields[0].upper()

    #"""This checks all add line by checking it holds 4 fields to be added and ensures what quantity is equal to"""
    if action_input == "ADD":
        if len(fields) != 4:
            return None
        try:
            quantity = int(fields[2])
        except ValueError:
            return None
        return (action_input, fields[1], quantity, fields[3])

    #"""This checks all remove line by checking it holding 3 fields so it can be verified"""
    elif action_input == "REMOVE":
        if len(fields) != 3:
            return None
        try:
            quantity = int(fields[2])
        except ValueError:
            return None
        return(action_input, fields[1], quantity)

    #"""This checks all search line by checking it holding 2 fields so it can be verified"""
    elif action_input == "SEARCH":
        if len(fields) != 2 or not fields[1]:
            return None
        return (action_input, fields[1])

    return None
    """TODO: write your own docstring. What makes an ADD, REMOVE, or
    SEARCH line valid? What do you return for a valid line, and what for
    an invalid one?"""
    # TODO: implement. One choice worth making on purpose: a quantity can
    # be present but not a number ("five"). Wrap int(quantity) in a
    # try/except ValueError. That asks Python "did this work?" instead
    # of trying to predict every way it could fail.
    pass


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
    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    pass


def find_item(items, name):
    """Search items for a book matching names, ignoring case and extra whitespace.
    Return the matching BookInventory if found, if not it will return None. """
    for item in items.values():
        if item.book_title.strip().lower() == name.strip().lower():
            return item
    return None
    # TODO: implement
    pass


def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("../data/bookstore_transactions.txt")

#for line_number, line in enumerate(lines[26:31], start=1):
#    result = validate_line(line)
#    print(f"Line {line_number}: {result}")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
