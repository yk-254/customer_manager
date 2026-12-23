
from models import Customer
from services import CustomerService


def test_add_customer():
    service = CustomerService()

    customer = Customer(
        customer_id=1,
        name="Ali",
        phone="09123456789",
        email="ali@gmail.com",
        age=25
    )

    service.add_customer(customer)

    assert len(service.customers) == 1
