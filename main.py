from models import Customer
from services import CustomerService
from storage import save_customers, load_customers
if __name__ == "__main__":
   customer1 = Customer(
    1,
    "Ali",
    "09123456789",
    "ali@gmail.com",
    25
   )


   customer2 = Customer(
       2,
       "Reza",
       "09133456789",
       "reza@gmail.com",
       26
      )
   customer3 = Customer(
       3,
       "Rezsdfa",
       "091353456789",
       "re55za@gmail.com",
       26
      )

   customer2.age=28
   

   customer_list=CustomerService()
   customer_list.add_customer(customer1)
   customer_list.add_customer(customer2)
   customer_list.add_customer(customer3)
   customer_list.show_customers()

   found_customer = customer_list.find_customer(1)
   if found_customer:
       print("Customer found:")
       customer_list.update_customer(1,"Ali Reza","09123456780")
       found_customer.display_info()
   else:
       print("Customer not found.")
   found_customer = customer_list.find_customer(2)
   if found_customer:
       print("Customer found:")
       customer_list.delete_customer(2)
       found_customer.display_info()
   else:
       print("Customer not found.")

#    print(customer_list.customers)
   save_customers(customer_list.customers, 'data/customers.json')
   loaded_customers = load_customers('data/customers.json')
   list_of_customers=[Customer(**customer) for customer in loaded_customers]
   
   for customer in list_of_customers:
       customer.display_info()

    