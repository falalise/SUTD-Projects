import streamlit as st 

## The logic for the calculation is stored in functions in mylibrary.py 
import Streamlit_Ticketing_Website.mylibrary as mylibrary
import pandas as pd
from datetime import date
## User Interface ---------------------------------------------------------------------
## This file shows you streamlit code for two parts.
## Data Entry - how to make widgets to get the user inputs. 
## Calculation - how to get the result from the user inputs. 
## ------------------------------------------------------------------------------------


## Data Entry -------------------------------------------------------------------------
## Shows you the code to 
## 1) write a text on the screen
## 2) obtain a number input from the user using a box
## 3) obtain a number input from the user using a slider
## 4) allow user to select one out of several choices using a radio button
## The key attribute enables you to retrieve the data entered for that widget from st.session_state 
## ------------------------------------------------------------------------------------


discount_text = "80%"


st.title("Welcome to Sunnyside Adventure Park!", text_alignment="center")
st.image("images/sunnyside.png")

Ticket_price = pd.DataFrame(
    {
    "Ticket Pricing": ["Adult", "Children"],
    "Off-Peak": ["$10.00", " $5.00"],
    "Peak":[" \$20.00", "\$10.00"],
    "Express Pricing":["\$10.00","\$5.00"], 
    
    }
)

st.table(Ticket_price, hide_index=True)

st.write(f"Ticket Prices are doubled during Weekends, Buying 4 or more tickets qualifies for an 20% discount")
selected_date = st.date_input("Select a date", min_value=date.today())

adults = st.number_input("Number of adults", min_value=0, max_value=10, step=1, key="adults")

children = st.number_input("Number of children", min_value=0, max_value=10, step=1, key="children")

ticket_type = mylibrary.get_ticket_type(selected_date)
st.write(f"You have selected a {ticket_type} Date & {adults+children} tickets")

# st.slider("How many audio guides do you want to rent?", min_value=0, max_value=3, step=1, key="rental")
audio_guide = st.number_input("How many audio guides do you want to rent?", min_value=0, max_value=adults+children, step=1, key="rental")

express_pass = st.radio("Express Pass?", 
        ["Yes", "No"], captions=["Adult - $10, Children - $5", "Dont be a bum"])





ticket_type = ""

## Calculation -------------------------------------------------------------------------
## Shows you the code to 
## 1) declare a button and detect if it is clicked through the if-statement 
## 2) obtain the user's inputs from the respective widgets using st.session_state 
## 3) call the functions in mylibrary.py to get the result
## 4) display the outcome in a streamlit table using a python dictionary 
## ------------------------------------------------------------------------------------ 
if st.button('Calculate Total'):
    st.write('Calculating Your Total ...')

    adults = st.session_state.adults
    children = st.session_state.children 
    rental = st.session_state.rental 

    #express price, adult - $10, children - $5
    adults_express = 10*(adults)
    children_express = 5*(children)
    express_price = adults_express + children_express


    ticket_type = mylibrary.get_ticket_type(selected_date)
    pass_type = mylibrary.get_pass_type(express_pass)
    multiplier = mylibrary.Multiplier[ticket_type]
    total_tickets = adults+children

    
    

    adults_price, children_price = mylibrary.calculate_total(adults, children)
    guides_cost = mylibrary.audio_guides(st.session_state.rental)
    total_price = mylibrary.check_discount(adults,children,rental,selected_date,express_price)
    adults_price *= multiplier
    children_price *= multiplier

    data = {"Ticket Type": f"{ticket_type}",
                "Total Price for Adults": f"${adults_price:.2f}",
                "Total Price for Children": f"${children_price:.2f}",
                "Audio guides cost": f"${guides_cost:.2f}",
                "Total you have to pay": f"${total_price:.2f}"
                }

    data_express = {"Ticket Type": f"{ticket_type} ({pass_type})",
            "Total Price for Adults": f"${adults_price:.2f} (+ ${adults_express:.2f})",
            "Total Price for Children": f"${children_price:.2f} (+ ${children_express:.2f})",
            "Audio guides cost": f"${guides_cost:.2f}",
            "Total you have to pay": f"${total_price:.2f}"
            }
    if express_pass == "No":
        st.table(data)
    else:   
        st.table(data_express)

    if total_tickets >= 4:
        st.write("YOU QUALIFIED FOR THE FAMILY DISCOUNT!! ")
    else:
        st.write(f"You need {4 - total_tickets} more tickets to qualify for the 20% discount")

else:
    st.write('Please Key In The Quantity')



# home_page = st.Page("app.py", title="Home", default=True)
# test_page = st.Page("test.py", title="Test")

# pg = st.navigation([home_page, test_page], position="hidden")

# pages = {
#     "Home": home_page,
#     "Test": test_page,
# }

# selected = st.pills(
#     label="Navigation",
#     options=list(pages.keys()),
#     default="Home" if pg == home_page else "Test",
#     label_visibility="collapsed"
# )

# if selected and pages[selected] != pg:
#     st.switch_page(pages[selected])

# pg.run()
