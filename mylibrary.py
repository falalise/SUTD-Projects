## Business Logic ---------------------------------------------------------------------
## This file stores functions that implement the business logic.
## 1) calculate_total: Takes in the number of adults and children and returns the total price. 
## Currently, it returns 0,0. Modify the code so that it returns the total price of the tickets. 
##
## 2) audio_guides: Takes in the number of items and return the total price.
## Currently, it returns 0. Modify the code so that it returns the total price according to the number of items. 
## ------------------------------------------------------------------------------------


ADULT_PRICE = 10
CHILD_PRICE = 5
PRICE_PER_ITEM = 3
Multiplier = {"Peak": 2, "Off-Peak": 1}
Family_discount = 0.8
ticket_cost = 0


def get_ticket_type(selected_date):
    return "Peak" if selected_date.weekday() >= 5 else "Off-Peak"

def get_pass_type(express_pass):
    return "Express" if express_pass == "Yes" else "No"

def calculate_total(adults, children):    
    return adults * ADULT_PRICE, children * CHILD_PRICE

def audio_guides(items): 
    return items * PRICE_PER_ITEM


def check_discount(adults, children, items,selected_date,express_price):
    ticket_type = get_ticket_type(selected_date)
    

    adults_cost, children_cost = calculate_total(adults, children)
    tickets_cost = (adults_cost + children_cost) * Multiplier[ticket_type]

    if adults + children >= 4:
        tickets_cost *= Family_discount

    return round(tickets_cost + audio_guides(items)+ express_price, 2)
    

        
    
    


## Make It Yours ---------------------------------------------------------------------
## You are now ready to design your own ticketing scheme 
## And modify the code so that the web application works according to your design. 
## ------------------------------------------------------------------------------------
