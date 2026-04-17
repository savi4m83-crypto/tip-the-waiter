# Let's create a function total_calc() that helps us calculate and print out the total amount
#  paid at a restaurant. Given a bill amount and the percentage of the bill amount you decide
#  to pay us a tip (tip_perc ), this function calculates the total amount you should pay.


def total_calc(amount,tip):
    print(amount+(tip/100)*100)
    
amount=int(input("Enter your amount"))
tip=int(input("Enter your tip"))
total_calc(amount,tip)
