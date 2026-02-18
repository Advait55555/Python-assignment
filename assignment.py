#Part-A

# annual_salary = float(input('Whats your annual salary? \n'))
# portion_saved = float(input('What portion would you like to save (as a decimal)? \n'))
# total_cost = float(input('What is the total cost of your dream house? \n'))

# downpercent = 0.25
# down_payment = total_cost * downpercent      #calculate the pending money to be paid
# monthly_salary = annual_salary / 12                     #calculate the monthly salary
# monthly_savings = monthly_salary * portion_saved        #calculate monthly savings in salary
# total_months = down_payment / monthly_savings        #returning the months required to pay money

# print('The months required to pay enough money for the down payment is: ',total_months)

#Part-B

annual_salary = float(input('Whats your annual salary? \n'))
portion_saved = float(input('What portion would you like to save (as a decimal)? \n'))
total_cost = float(input('What is the total cost of your dream house? \n'))
annual_increase = float(input("Enter the annual increase every 6 months:"))

downpercent = 0.25
r = 0.04
current_savings = 0

required_deposit = total_cost * downpercent
monthly_salary = annual_salary / 12
monthly_savings = portion_saved * monthly_salary

total_months = 0
while current_savings < required_deposit:
    current_savings += monthly_savings + current_savings * r / 12
    total_months += 1
    if total_months % 6 == 0:
        annual_salary = annual_salary + (annual_salary * annual_increase)
        monthly_salary = annual_salary / 12
        monthly_savings = portion_saved * monthly_salary
print("Months to save :",total_months)

