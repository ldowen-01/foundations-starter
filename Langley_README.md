# Homework Assignment: Nested Loops!

# Objective:
The objective of this homework is to create a store/cafe/restaurant! 
This cafe must include a menu with prices of items, as well as integrate a money system that is influenced by a user input. 
This could be done in many different ways: For example, have the user select items to buy from the menu and calculate the total cost at the end. 
Another way could be to ask a user for a starting amount of money and subtract prices as you go. There are many ways to do this! 
The main goal is to code a way for a user to “buy” items from an inventory of priced items. 

## Skill: This homework focuses on `for` and `while` loops.

For this homework, you need to complete 6 tasks:
 1. Create a welcome statement in `main` and update function calls
 2. Create a menu for a cafe or restaurant
 3. Fill out the `money_amt` function
 4. Fill out the `print_menu` function
 5. Fill out the `wallet` function
 6. Fill out the `buy` function

So you understand what the result could look like:

```
Welcome to Langley's Coffee Shop!
MENU:
iced coffee: $4.50
latte: $3.50
hot tea: $2.00
apple cider: $3.00
croissant: $1.50
brownie: $1.50
bagel: $3.50
How much would you like to spend today? (numbers only, no special symbols needed): 10
You currently have $10 dollars!
What would you like to buy? Please select one item. (q to quit): iced coffee
Here is your iced coffee! Enjoy!
You currently have 5.5 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): brownie
Here is your brownie! Enjoy!
You currently have 4.0 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): no
Have a nice day!
```

# Remember these?

## global variables 
using global variables turns them from local into global variables meaning that they are visible to to all functions and a member of the global context.

## `break`  
using `break` within a loop will terminate the loop and the execution will just continue onto the next line of code

## `continue` 
using `continue` will skip what is not executed in the body of th eloop and immediately skip to the next iteration of the loop and jump to the top again If continue is used inside a for loop, it will jump to the next iteration 


## Complete the six functions described below. The provided `main()` calls them in order. 

## Part 1: welcome
Create a welcome statement in `main`. Call all other functions there too! 

## Part 2: menu
Create an inventory for a store. Create a variable and store each item within the list (or dictionary).
Assign prices to each item in the list by using the format:

`"item": 0.00`

## Part 3: money_amt
This function serves as a space to store a value (money in this case). Make sure to assign money as a global variable. For now, the amount should be set at `0`. Your code should allow this value to be updated later by user_input.

## Part 4: print_menu
Here, we want to print a menu so that the user can see both the items on the menu and what they cost. A loop can be used to print the menu and show the prices using fancy print. 
Hint: `menu` should also be a global variable

## Part 5: wallet
This function serves as a place that uses the `global money` and updates it based on the amount the user inputs.
First, ask the user how much they would like to spend.
Then, print how much money they currently have.
If the global variable money is being used, the value of money should have changed to be the amount the user put in. 

## Part 6: buy
This function is where the user can select items to “buy” from the menu. Hint: Are global variables needed here? 

This loop is meant to check four conditions:

1. If the user inputs q, then keep on going to the next line (hint: continue or break?)
2. If what the user inputs is not on the menu, then the function should print: `Sorry, we do not serve that here.`
3. If what the user inputs is on the menu, check two things:
   * If the user has enough money to buy the item, print `Here is your ___! Enjoy!`. Make sure that a user’s balance changes based on what they have spent and have the function print what they have left to spend.
   * If the user does not have enough money, print error message: “Transaction Declined”, then move on to the next

4. Additional: Ask user if they would like to purchase anything else.
* If the answer is no, print `Have a nice day!`
* If the answer is yes, go back to the original message at the top of the buy function and repeat

# Output Examples
### A) Normal order: $10, latte, brownie, q, no

```
Welcome to Langley's Coffee Shop!
MENU:
iced coffee: $4.50
latte: $3.50
hot tea: $2.00
apple cider: $3.00
croissant: $1.50
brownie: $1.50
bagel: $3.50
How much would you like to spend today? (numbers only, no special symbols needed): 10
You currently have $10 dollars!
What would you like to buy? Please select one item. (q to quit): latte
Here is your latte! Enjoy!
You currently have 6.5 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): brownie
Here is your brownie! Enjoy!
You currently have 5.0 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): no
Have a nice day!
```

### B) Don’t have item: $10, cookie, iced coffee, q, no
```
Welcome to Langley's Coffee Shop!
MENU:
iced coffee: $4.50
latte: $3.50
hot tea: $2.00
apple cider: $3.00
croissant: $1.50
brownie: $1.50
bagel: $3.50
How much would you like to spend today? (numbers only, no special symbols needed): 10
You currently have $10 dollars!
What would you like to buy? Please select one item. (q to quit): cookie
Sorry, we do not serve that here.
What would you like to buy? Please select one item. (q to quit): iced coffee
Here is your iced coffee! Enjoy!
You currently have 5.5 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): no
Have a nice day!
```

### C) Not enough money: $6, apple cider, iced coffee, yes, hot tea, q, no

```
Welcome to Langley's Coffee Shop!
MENU:
iced coffee: $4.50
latte: $3.50
hot tea: $2.00
apple cider: $3.00
croissant: $1.50
brownie: $1.50
bagel: $3.50
How much would you like to spend today? (numbers only, no special symbols needed): 6
You currently have $6 dollars!
What would you like to buy? Please select one item. (q to quit): apple cider
Here is your apple cider! Enjoy!
You currently have 3.0 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): iced coffee
Transaction Declined
Would you like to purchase anything else? (yes/no): yes
What would you like to buy? Please select one item. (q to quit): hot tea
Here is your hot tea! Enjoy!
You currently have 1.0 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): no
Have a nice day!
```

### D) Done with order but changed mind: $10, bagel, q, yes, hot tea, q, no

```
Welcome to Langley's Coffee Shop!
MENU:
iced coffee: $4.50
latte: $3.50
hot tea: $2.00
apple cider: $3.00
croissant: $1.50
brownie: $1.50
bagel: $3.50
How much would you like to spend today? (numbers only, no special symbols needed): 10
You currently have $10 dollars!
What would you like to buy? Please select one item. (q to quit): bagel
Here is your bagel! Enjoy!
You currently have 6.5 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): yes
What would you like to buy? Please select one item. (q to quit): hot tea
Here is your hot tea! Enjoy!
You currently have 4.5 dollars left to spend.
What would you like to buy? Please select one item. (q to quit): q
Would you like to purchase anything else? (yes/no): no
Have a nice day!
```

## Homework Learning Outcomes & Misconceptions: 

### Learning Outcomes: Nested Loops

For this homework assignment, nested loops are the main theme. By using both `for` or `while` loops, students can create and operate a cafe/restaurant that has an inventory of buyable items. They must write code that allows the user to “buy” items from the store. They must come up with a way to update the inventory of items as well as update the user’s wallet/remaining balance.

Aside from loops, students will also practice skills like using keywords `break` and `continue`, using global variables, implementing fancy print, and using a dictionary.

### Misconceptions: 

* <ins> Having the correct indentations</ins> seems be a common mistake when working with  `for` or `while` loops. Here, students are tasked with using loops that check different conditions. They will be using `While True`, `if`, `elif`, and `else`, which all require the proper indentation to work. 
  
* <ins> Understanding the difference between `for` or `while` loops</ins> is another common struggle that this homework addresses. `for` loops are used a specific number of times, usually determined by a range or set of things. `while` loops run until it reaches a set condition.
  
* <ins>Misunderstanding how `break` and `continue` work within a loop</ins> is another common mistake too. Students will need to use both in order to run the cafe smoothly. This also pertains to indentation, students usually understand what `break` and `continue` do, but using them effectively with the correct indentation can be a challenge. 


# In-Class Activity

### Find all materials in Final Instructor Guide pdf on main page

## In-Class Activity Learning Outcomes & Misconceptions: 

In this in-class activity, students will get to play around with different types of string methods. Overall, the activity introduces different string methods and their uses. The activity is a set of different examples in python tutor that allow students to edit and work with different string methods. The examples will also allow students to see and identify some common misconceptions about strings. 

**Common mistakes:**
* “Strings can be changed.” This is false, strings are <ins>immutable</ins>. This means that when anything is done to a string (like append, concatenate, strip, etc) a new string is created.
* “Strings start at index 1.” This is false, the index of a string always starts at index <ins>0</ins>. The length of a sting always includes spaces and special characters. 





