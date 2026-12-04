#make inventory of items with dictionary of costs
cost = {"iced coffee": 4.50, "latte": 3.50 , "hot tea": 2.00, "apple cider": 3.00, "croissant": 1.50, "brownie": 1.50, "bagel": 3.50}
menu = ("iced coffee", "latte", "hot tea", "apple cider", "croissant", "brownie", "bagel")

# assign cost to each menu item
iced_coffee_cost = cost["iced coffee"]
latte_cost = cost["latte"]
hot_tea_cost = cost["hot tea"]
apple_cider_cost = cost["apple cider"]
croissant_cost = cost["croissant"]
brownie_cost = cost["brownie"]
bagel_cost = cost["bagel"]

#empty money inventory
money = []

def restock(item):
    global menu
    menu.append(item)


def wallet():
    """This function asks for user money amount and updates wallet"""
    #ask user for amoutj of money they have, store that in money index
    money = int(input("Please enter how much money you have (no special symbols needed): "))
    
    print("You currently have",money, "dollars!")
    
    
    """This function asks user what they would like to buy, user selects an item from the menu,
the menu inventory is updated."""
    # I need to also figure out how to assign values
    #(prices) to each item in the menu, and then update
    #how much money the user has left
    
    
def order():
    global menu
    
    #print menu
    print(f"Here is the menu: {menu}")
    
    #ask user what they would like to buy
    user_input = input("What would you like to buy? (q to quit): ")

    while (user_input != "q" and user_input in menu):
        
        #check if item is in stock
        if user_input in menu:
            #remove item from the menu inventory
            menu.remove(user_input)
            print(f"Here is your {user_input}! Enjoy!")
        

        #if item is already selected or out of stock, 
        else:
            print(f"So sorry, we are all out of {user_input}")
            print(f"Come back tomorrow and we'll have your order ready")
        
        #print the remaining inventory of the menu with the items removed 
    print(f"Remaining inventory: {menu}\n")
        
    # example of how this would work: subtract the amount pertainging to specfic item in the menu
    #from the money amount whihc has been updated based on the number the user put in
    remaining_balance = money - iced_coffee_cost
    

    #fix the formatting here and make sure user can still buy items
    print(f"You currently have {remaining_balance} dollars left to spend.")
    user_input = input("What would you like to buy next? (q to quit): ")
    
    
#There is another way to work with prices without subtracting from a users wallet,
#or using a budget in the first place. I could also instead calculate the total cost of all of the items
#in the user's cart at the end
    
    
    #calculate total cost 


def main():
    #welcome statement here
    print("Welcome to Langley's Coffee Shop!")
    
    #call functions below
    wallet()
    order()
    restock(item)

if __name__ == "__main__":
    main()