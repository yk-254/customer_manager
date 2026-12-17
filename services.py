class CustomerService:
    def __init__(self):
       self.customers = []
    def add_customer(self,customer):
       self.customers.append(customer)

    def show_customers(self):
       for customer in self.customers:
           customer.display_info()
    
    def find_customer(self, customer_id):
       for customer in self.customers:
          if(customer.customer_id==customer_id):
            return customer
       return None

    def update_customer(self,customer_id,name,phone):
       customer=self.find_customer(customer_id)
       if(customer!=None):
        customer.name=name
        customer.phone=phone
        return True
       return False

    def delete_customer(self,customer_id):
        customer=self.find_customer(customer_id)
        if(customer!=None):
            self.customers.remove(customer)
            return True
        return False