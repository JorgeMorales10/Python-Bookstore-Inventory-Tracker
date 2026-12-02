# Written Reflection

> **Instructions (delete before your final push):** this file has six
> required sections. Fill each one in based on what you actually built,
> not a generic textbook answer. Every block like this one, starting with
> **Instructions (delete before your final push)**, is guidance from us.
> **Delete each one, and every `_TODO_`, once you've written your
> answer.** Keep the `##` headings and your own writing.

## Assumptions (Question, Assumption, Risk)

> **Instructions (delete before your final push):** list at least 2
> things your stakeholder didn't say that your code still had to decide,
> such as what counts as "low stock." For each one, fill in:
> **Question:** what wasn't specified? **Assumption:** what did you
> decide? **Risk:** what goes wrong if the assumption is wrong, and how
> would you check it?

1. Assumption 1
   - **Question:** _What counts as running out for books?_
   - **Assumption:** _My assumption is that for running out or low on stock it will have to have a quantity of less than 9 books at least to restock._
   - **Risk:** _The risk is that it could ruin the daily sales of books and could confuse the stakeholder of the amount of books that aren't getting restock and it could hit zero before a chance to gain more._
2. Assumption 2
   - **Question:** _Is this data be collecting on one day or is it separate days?_
   - **Assumption:** _My assumption is that each of these data are being collected all in one day and the result will show me the day full result._
   - **Risk:** _Not knowing the date or time of the data being collected could create a misinformed data and could be misused of what will be needed for the day or for the time._

## The 3+ edge cases you found and handled

> **Instructions (delete before your final push):** for each one, give
> the exact line from your data file, what was wrong with it, and what
> your code does about it. Say whether it skips the line or fixes it. See
> `data/SOURCE.md` for the full list of edge-case types. You need at
> least 3 different types.

1. _On line 177 and 179 shows 'ADD' with a quantity that isn't a number showing "ADD, Little Women, five, Classic" and another being N/A, my code skips the line and continues on with the rest of the others._
2. _On line 309 it shows "ADDD" for the command where it is misspelled and my cade skips the line ignoring it._
3. _On line 359 it shows multiple fields than usual where it makes my code skip it._

## Function scope

> **Instructions (delete before your final push):** in your own words,
> why doesn't a variable created inside one of your functions change a
> variable with the same name somewhere else in the script? What would
> break if every variable were visible everywhere?

_The reason a variable created inside one function doesn't change a variable with the same name somewhere else in the script because it gets defined in a different way to be used for that specific function and wouldn't get interrupted when trying to be used. If a variable were visible everywhere then it would lead to collision with other works and could bring an unknown affect to it and wouldn't be possible to fix._

## Search complexity: linear scan vs. dict lookup

> **Instructions (delete before your final push):** which data structure
> holds your items (a list, a dict keyed by name, or something else)? How
> does `find_item` look an item up by name? Label your `find_item`'s time
> complexity: O(n) for a linear scan, or O(1) on average for a dict
> lookup. Then explain, using your own code, what happens to
> `find_item`'s runtime if the inventory grows from about 25 items to
> 10,000.

_The data structure that holds my items is a dictionary that is key to using key variables labeling with its own keys helping it discover each lines quickly. The way 'find_item' look an item by name is by looking for the exact key variable its asking by 'items.values()' which doesn't scan through a whole list, which makes it a O(1) average. Even if grows about 25 items to 10,000 it will keep the same pace while print_summary will scan through every item on the list making it an O(n)._

## AI-assisted edge-case discovery

> **Instructions (delete before your final push):** your data file has
> more edge cases than the 3 you need, and real business data has
> problems nobody planted on purpose. In 1-2 sentences each: what prompt
> would you give an AI assistant to help you think of more kinds of bad
> or unexpected input than you found by hand? How would you check its
> suggestions before trusting them? Name a specific check, not "I'd be
> careful."

_The prompt I would give AI assistant is to double check my validate_line to see if it can explain any missing factors that can cause an error to the function I created. I would ask it give me at least 3 different examples that my function would miss and not be able to notice the error. I would double check the AI assistant by creating a test field with my function before trying any new code to double check it and if it would be necessary through the scenario._

## One real AI prompt, checked

> **Instructions (delete before your final push):** paste one prompt you
> actually used with an AI during this sprint, word for word, in the box
> below. Then fill in the four lines under it:
>
> - **Technique:** which technique(s) it uses (Task / Context / Evidence /
>   Output, one-shot, XML tags, plan mode, tests and edge cases), and
>   where each one shows up in the prompt.
> - **What came back:** the AI's answer, trimmed but not reworded.
> - **How I checked it:** one concrete check you ran yourself: a case you
>   worked by hand, a test you wrote, or re-running your code on your
>   data file.
> - **What the check showed:** was the answer right, partly right, or
>   wrong? What did you keep, change or throw out?
>
> Didn't use AI? Write the prompt you would have used, label it "not
> sent", and run the same check on your own code instead.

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

- **Technique:** _When asking AI assistant for help I notice that it used context to view what _
- **What came back:** _1.Negative or zero quantities(<=0), 2. Blank book tiles or Blank genres(""), 3. Book tiles containing comma, 4. Non-String Input("None" or an Integer passed instead of a str)_
- **How I checked it:** _TODO_
- **What the check showed:** _TODO_
