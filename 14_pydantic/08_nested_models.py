from pydantic import BaseModel
from typing import List


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    addresses: Address


address = Address(city="Mumbai", street="123, Baker Street", postal_code="400001")
user = User(id=1, name="John Doe", email="aa@aa.in", addresses=address)

# or you can also do like this


user_data = {
    "id": 2,
    "name": "Jane Doe",
    "email": "aa@aa.in",
    "addresses": {
        "street": "456, Elm Street",
        "city": "Delhi",
        "postal_code": "110001",
    },
}

user2 = User(**user_data)
print(user2)
