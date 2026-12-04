# Written Reflection

## Assumptions (Question, Assumption, Risk)

1. Assumption 1
   - **Question:** _What counts as running out for books?_
   - **Assumption:** _My assumption is that for running out or low on stock it will have to have a quantity of less than 9 books at least to restock._
   - **Risk:** _The risk is that it could ruin the daily sales of books and could confuse the stakeholder of the amount of books that aren't getting restock and it could hit zero before a chance to gain more._
2. Assumption 2
   - **Question:** _Is this data be collecting on one day or is it separate days?_
   - **Assumption:** _My assumption is that each of these data are being collected all in one day and the result will show me the day full result._
   - **Risk:** _Not knowing the date or time of the data being collected could create a misinformed data and could be misused of what will be needed for the day or for the time._

## The 3+ edge cases you found and handled

1. _On line 177 and 179 shows 'ADD' with a quantity that isn't a number showing "ADD, Little Women, five, Classic" and another being N/A, my code skips the line and continues on with the rest of the others._
2. _On line 309 it shows "ADDD" for the command where it is misspelled and my cade skips the line ignoring it._
3. _On line 359 it shows multiple fields than usual where it makes my code skip it._

## Function scope

_The reason a variable created inside one function doesn't change a variable with the same name somewhere else in the script because it gets defined in a different way to be used for that specific function and wouldn't get interrupted when trying to be used. If a variable were visible everywhere then it would lead to collision with other works and could bring an unknown affect to it and wouldn't be possible to fix._

## Search complexity: linear scan vs. dict lookup

_The data structure that holds my items is a dictionary that is key to using key variables labeling with its own keys helping it discover each lines quickly. The way 'find_item' look an item by name is by looking for the exact key variable its asking by 'items.values()' which doesn't scan through a whole list, which makes it a O(1) average. Even if grows about 25 items to 10,000 it will keep the same pace while print_summary will scan through every item on the list making it an O(n)._

## AI-assisted edge-case discovery

_The prompt I would give AI assistant is to double check my validate_line to see if it can explain any missing factors that can cause an error to the function I created. I would ask it give me at least 3 different examples that my function would miss and not be able to notice the error. I would double check the AI assistant by creating a test field with my function before trying any new code to double check it and if it would be necessary through the scenario._

## One real AI prompt, checked

```def validate_line(line):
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
        exce
        pt ValueError:
            return None
        return(action_input, fields[1], quantity)

    elif action_input == "SEARCH":
        if len(fields) != 2 or not fields[1]:
            return None
        return (action_input, fields[1])

    return None

this is my function, what are some errors that would pass through it and wouldn't be caught by it
```

- **Technique:** _When asking AI assistant for help I notice that it used context to view what I was for help with. I also asked it to build evidence to prove its point and for me to be able to test them on a run to see if it was true. I asked it to create an edge case where it could not be find through my own function._
- **What came back:** _1.Negative or zero quantities(<=0), 2. Blank book tiles or Blank genres(""), 3. Book tiles containing comma, 4. Non-String Input("None" or an Integer passed instead of a str)_
- **How I checked it:** _When given these points I asked it to create an example for me to try with the explanation it has brought to me. I would check each point they have given me to create a scenario where the edge case wouldn't be found._
- **What the check showed:** _The check showed that the validate_batch couldn't catch some of the edge cases that were missing from each component the AI assistant brought up. We did a test where we used an example it gave us to prove its point when testing it through it the validate_batch where it missed it._
