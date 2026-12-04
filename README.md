# Bookstore Inventory Tracker
 This is a Python command-tool that is meant to help track a Bookstore Inventory.

## Business Scenario
Maya is the Bookstore owner trying to create a system to check her inventory when she is running low of books, needing to search up the amount of books that are in stock specifying on each its own amount, and seeing if a certain book title is in stock.


## What It Does
- Reads each action_input or command ADD, REMOVE, SEARCH to build there fields, and checking each quantity to add or subtract it later. 
- It validates each line to see what would be consider a good input to the function and cleaning up the extra spaces, while skipping bad lines with a print of reason.
- It will print the summary of the books in stock with their quantity and showing the running low in stock books.

## Findings
- **I found that at least 19 lines were skipped**:
  - 2 that were not real items of books
  - 2 blank lines
  - 2 where quantities weren't integers
  - 3 were missing fields and 1 with an extra field
  - 1 misspelling
  - 9 where the quantities had no more in stock and were trying to get books or insufficient amount of books trying to be removed

- **There were at least 25 items that were tracked.**
- **At least 4 items that are low in stock.**
- **We need to restock the book 'Emma' because they get low quickly**

## Key Decisions
- The BookInventory class I created had at least 4 different attributes like action_input(the command), book_title(name of the book), quantity(the amount of books), genre(the kind of genre of books).
- Created a validation that would need a certain amount of fields for the commands to work and ensuring they don't get mixed with one another while testing them in the function
- Ensuring that when summarizing the rest of the books it wouldn't need to use the same variable but it's own to define it so it wouldn't get mixed up with another function.

## How to Run it
To run the application you would need to type out:
```
python3 analysis/inventory.py
```
## Reflection
- I notice that even though I made a good validation there would be some lines or edge cases that could still not be caught or read due the specifics findings I will need to create.
- I learned on how to best use it and building up different variables with different functions so it wouldn't overlapped one another and building transactions through these.
