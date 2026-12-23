from models import Customer
from services import CustomerService
from storage import save_customers, load_customers
def get_valid_customer_id():
       while True:
           try:
               customer_id = int(input("Enter customer ID: "))
               if customer_id > 0:
                   break
               else:
                   print("Customer ID must be positive")
           except ValueError:
               print("Enter a valid customer ID")
       return customer_id
def get_valid_name():
       while True:
           name=input("Enter customer name: ").strip()
           if not name or name.isspace():
               print("Name cannot be empty")
               continue
           break
       return name
def get_valid_phone():
       while True:
           phone=input("Enter customer phone: ").strip()
           if not phone or phone.isspace():
               print("Phone cannot be empty")
               continue
           elif not phone.isdigit():
               print("Phone number must contain only digits")
               continue
           elif len(phone)!=11:
               print("Phone number must be 11 digits")
               continue
           break
       return phone
   
def get_valid_email():
       while True:
           email=input("Enter customer email: ").strip()
           
           if not email or email.isspace():
               print("Email cannot be empty")
               continue
           
           elif " " in email:
               print("Email cannot contain spaces")
               continue
           elif email.count('@') != 1:
               print("Email must contain exactly one '@'")
               continue
           email_parts=email.split('@',1)
           if not email_parts[1] or email_parts[1].isspace():
                print("Email cannot have empty domain part")
                continue
           elif "." not in email_parts[1]:
                print("Email must contain '.' after '@'")
                continue
           elif email_parts[1].startswith('.') or email_parts[1].endswith('.'):
               print("Domain part of email cannot start or end with '.'")
               continue
           elif not email_parts[0] or email_parts[0].isspace():
               print("Email cannot start with empty local part")
               continue
           
           break
       return email
def get_valid_age():
       while True:
            try:
                age=int(input("Enter customer age: "))
                if (0<age<=120):
                    break
                else:
                    print("wrong age")
            except ValueError:
                print("enter correct age")
       return age
if __name__ == "__main__":
   loaded_customers = load_customers('data/customers.json')
   list_of_customers=[Customer(**customer) for customer in loaded_customers]
   customer_list=CustomerService()
   for customer in list_of_customers:
        customer_list.add_customer(customer)
   while True:
       choice=input("===== Customer Management =====\n"
                    "1. Add Customer\n"
                    "2. Show Customers\n"
                    "3. Find Customer\n"
                    "4. Update Customer\n"
                    "5. Delete Customer\n"
                    "6. Exit\n")
       if choice == "1":
           new_customer = Customer(
                  customer_id=customer_list.max_id()+1,
                  name=get_valid_name(),
                  phone=get_valid_phone(),
                  email=get_valid_email(),
                  age=get_valid_age()
              )
           customer_list.add_customer(new_customer)
           save_customers(customer_list.customers, 'data/customers.json')
       elif choice == "2":
           customer_list.show_customers()
       elif choice == "3":
           customer_id = get_valid_customer_id()
           customer = customer_list.find_customer(customer_id)
           if customer:
               print(customer.to_dict())
           else:
               print("Customer not found")
           
       elif choice == "4":
           customer_id = get_valid_customer_id()
           customer = customer_list.find_customer(customer_id)
           if(customer!=None):
                updated = customer_list.update_customer(customer,
                    name=get_valid_name(),
                    phone=get_valid_phone(),
                    email=get_valid_email(),
                    age=get_valid_age()
                    )
                if updated:
                    save_customers(customer_list.customers, 'data/customers.json')
                    print("Customer updated successfully")
           else:
               print("Customer not found")
           
       elif choice == "5":
           customer_id = get_valid_customer_id()
           customer = customer_list.find_customer(customer_id)
           if customer is None:
               print("Customer not found")
               continue
           deleted = customer_list.delete_customer(customer)
           if deleted:
               save_customers(customer_list.customers, 'data/customers.json')
               print("Customer deleted successfully")
           
       elif choice == "6":
           break
       else:
           print("Invalid choice. Please try again.")
   
   
   
   
    
   
   

   
   
   
   

    