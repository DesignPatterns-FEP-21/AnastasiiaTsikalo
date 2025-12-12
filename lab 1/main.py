from customer import Customer
from mobile_operator import Operator
from bill import Bill

operator1 = Operator(1, "Kyivstar", talkingCharge=2.0, messageCost=0.5, networkCharge=0.1, discountRate=10)
operator2 = Operator(2, "Vodafone", talkingCharge=1.8, messageCost=0.4, networkCharge=0.12, discountRate=5)
operator3 = Operator(3, "lifecell", talkingCharge=2.2, messageCost=0.6, networkCharge=0.09, discountRate=15)

print("=== Mobile communication system with choice of operator ===\n")

customer1 = Customer(1, "Iryna", 25, [operator1, operator2], Bill(None), 100, 0)
customer2 = Customer(2, "Oksana", 22, [operator2, operator3], Bill(None), 100, 0)

customer1.get_bill().customer = customer1
customer2.get_bill().customer = customer2

customer1.show_available_operators()
customer2.show_available_operators()

print("\n=== Using services through different operators ===\n")

# Using services through current operators
customer1.talk(10, customer2)
customer1.message(5, customer2)

customer1.switch_operator(1)  # Switch to Vodafone
customer1.connection(100)

customer2.talk(5, customer1, 1)  
customer2.message(3, customer1, 0)  

# Switch back to first operator
customer1.switch_operator(0)
customer1.connection(50)

print("\n=== Final bills ===")
print(f"Bill {customer1.name}: {customer1.get_bill().get_total():.2f} hrn")  
print(f"Bill {customer2.name}: {customer2.get_bill().get_total():.2f} hrn") 

print("\n=== Tariff comparison ===")
print(f"Kyivstar: talk {operator1.talkingCharge}hrn/min, SMS {operator1.messageCost}hrn")
print(f"Vodafone: talk {operator2.talkingCharge}hrn/min, SMS {operator2.messageCost}hrn")
print(f"lifecell: talk {operator3.talkingCharge}hrn/min, SMS {operator3.messageCost}hrn")