from src.models import Company, User
from src.transformer import transform_user, transform_users


def create_test_user():
    return User(
        id=1,
        name="John Doe",
        username="johndoe",
        email="john@example.com",
        company=Company(name="Test Company"),
    )


def test_transform_user():

    user = create_test_user()

    customer = transform_user(user)

    assert customer.id == 1
    assert customer.customer_name == "JOHN DOE"
    assert customer.email == "john@example.com"
    assert customer.company == "Test Company"
    assert customer.status == "active"


def test_transform_users():

    users = [
        create_test_user(),
        create_test_user(),
    ]

    customers = transform_users(users)

    assert len(customers) == 2
    assert customers[0].customer_name == "JOHN DOE"
