import json

def save_customers(customers):
    customers_list=[customer.to_dict()  for customer in customers]
    
    with open('data/customers.json', 'w') as file:
       json.dump(customers_list, file, indent=4)
   