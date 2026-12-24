MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
            "milk":0
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,

}

def resource_check(user_input):
    if resources["water"]<MENU[user_input]["ingredients"]["water"]:
        print("Sorry, you don't have enough water.")
    elif resources["milk"]<MENU[user_input]["ingredients"]["milk"]:
        print("Sorry, you don't have enough milk.")
    elif resources["coffee"]<MENU[user_input]["ingredients"]["coffee"]:
        print("Sorry, you don't have enough coffee.")
    else:
        return True



def transaction(quarters,dimes,nickles,pennies):
    count=quarters*0.25+dimes*0.10+nickles*0.05+pennies*0.01
    if count<MENU[user_input]["cost"]:
        print('''Sorry that's not enough money. Money refunded.''')
        return False
    elif count>=MENU[user_input]["cost"]:
        refundable=count-MENU[user_input]["cost"]
        print(f"Here is ${refundable:.2f} dollars in change.")
        resources["water"]-=MENU[user_input]["ingredients"]["water"]
        resources["milk"]-=MENU[user_input]["ingredients"]["milk"]
        resources["coffee"]-=MENU[user_input]["ingredients"]["coffee"]
        return True
machine_on=True
income_earn=0
while machine_on:

    user_input=input("What would you like? (espresso/latte/cappuccino):").lower()
    if user_input=="off":
        machine_on=False
        break
    elif user_input=="report":
        for key,value in resources.items():
            print(f"{key}: {value}")
        print(f"Money:{income_earn}")
    elif user_input in MENU:
            if (resource_check(user_input))==True:
                print("Please insert coins")
                quarters = int(input("How many quarters?"))
                dimes = int(input("How many dimes?"))
                nickles = int(input("How many nickles?"))
                pennies = int(input("How many pennies?"))
                a=transaction(quarters,dimes,nickles,pennies)
                if a==True:
                    print(f"Here is your {user_input}. Enjoy!")
                    income_earn += MENU[user_input]["cost"]
    else:
        print("We only serve 'espresso', 'latte', or 'cappuccino'.")