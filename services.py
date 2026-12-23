class CustomerService:
    def __init__(self):
       self.customers = []
    def add_customer(self,customer):
       if not self.exists_customer(customer.customer_id):
           self.customers.append(customer)
       else:
           print(f"Customer with ID {customer.customer_id} already exists.")

    def exists_customer(self, customer_id):
       return self.find_customer(customer_id) is not None
    def max_id(self):
       if not self.customers:
           return 0
       return max(customer.customer_id for customer in self.customers)
    def show_customers(self):
       if not self.customers:
           print("No customers found.")

       else:
           for customer in self.customers:
            customer.display_info()
    
    def find_customer(self, customer_id):
       for customer in self.customers:
          if(customer.customer_id==customer_id):
            return customer
       return None

    def update_customer(self,customer,name,phone,email,age):
        customer.name=name
        customer.phone=phone
        customer.email=email
        customer.age=age
        return True
       

    def delete_customer(self,customer):
        self.customers.remove(customer)
        return True