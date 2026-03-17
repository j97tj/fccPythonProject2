import budgetApp
from budgetApp import create_spend_chart

food = budgetApp.Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')
clothing = budgetApp.Category('Clothing')
food.transfer(50, clothing)
print(food)
print(create_spend_chart([food, clothing]))