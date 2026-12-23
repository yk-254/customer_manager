import json

def save_customers(customers,filename='data/customers.json'):
    customers_list=[customer.to_dict()  for customer in customers]
    with open(filename, 'w') as file:
       json.dump(customers_list, file, indent=4)

def load_customers(filename='data/customers.json'):
    try:
        with open(filename,'r') as file:
            customers_list = json.load(file)
            return customers_list
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error decoding JSON from file:", filename)
        return []
    
   