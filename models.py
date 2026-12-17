class Customer:

    def __init__(self, customer_id, name, phone, email, age):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.email = email
        self.age = age

    def display_info(self):
        print(f"ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Age: {self.age}")

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'name': self.name,
            'phone': self.phone,
            'email': self.email,
            'age': self.age
        }