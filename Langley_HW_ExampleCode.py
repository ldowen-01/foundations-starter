
#Part 1: Welcome Statement (see main)


# Part 2: Create a menu for a cafe
#make inventory of items with dictionary of menus
menu = {"iced coffee": 4.50, "latte": 3.50 , "hot tea": 2.00, "apple cider": 3.00, "croissant": 1.50, "brownie": 1.50, "bagel": 3.50}

# Part 3:
# complete the function money_amt() below
#empty money inventory
def money_amt():
    """This function is an empty inventory for a user's money
    that can be updated later based on user_input. money is also a gloabl variable"""
    global money
    money = [0]

# Part 4: Complete the function "print_menu" below. 
# function to print the menu with the prices
def print_menu():
    """This function assigns menu to a global variable. It also prints the Menu with
    both the items and their prices"""
    global menu
    print ("MENU:")
    for Key, value in menu.items():
        print (f"{Key}: ${value:.2f}")
        

# Part 5: Complete the function "wallet" below

# function to get an amount from user and update the wallet 
def wallet():
    """This function asks for user money amount and updates wallet"""
    #ask user for amount of money they have, store that in global money 

    global money

       
    money = int(input("How much would you like to spend today? (numbers only, no special symbols needed): "))
    
        #print how much they have
    print(f"You currently have ${money} dollars!")
            
            

# Part 6:  Complete the function "buy" below
def buy():
    """ This function asks user to select a menu item. If it's within their price range,
    it prints which one they have selected. If they don't have enough money, then it prints error message.
    Additionally, money is updated based on the menu of the item by subtracting the price from money
    amount established by user in wallet function"""
    
    #global variables
    global money
    global menu
    
    
    #Check that money amount is impacted by what is bought :
    #print(f"{user_input} costs {menu[user_input]} and you have {money}")
    #fix the formatting here and make sure user can still buy items
    #print(f"You currently have {money} dollars left to spend.")

    while True:
    #ask user what they would like to buy

        user_input = input("What would you like to buy? Please select one item. (q to quit): ")
        
        #q = break 
        if user_input == "q":
            break
        
        #if what they select is not on the menu
        if user_input not in menu.keys():
            print("Sorry, we do not serve that here.")
            continue
        
        #check if item is in stock
        if user_input in menu.keys():
            
            #if user's wallet amt is enough to buy item:
            if (money >= menu[user_input]):

                print(f"Here is your {user_input}! Enjoy!")
                #remainig balace is money minus the amount pertaining to the item the user selected
                money -= menu[user_input]
                print(f"You currently have {money} dollars left to spend.")

                
            elif (money <= menu[user_input]):
                print("Transaction Declined")
                break

    
    while True:
        user_input = input("Would you like to purchase anything else? (yes/no): ")
        
        if user_input == "no":
            print("Have a nice day!")
            break
        
        else:
            return buy()
   
    
def main():
    """This function calls all other functions above"""
    
    #welcome statement here
    print("Welcome to Langley's Coffee Shop!")
    
 
    #call functions below
    money_amt()
    print_menu()
    wallet()
    buy()


if __name__ == "__main__":
    main()
