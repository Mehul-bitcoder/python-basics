from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    created_at: datetime = datetime.now()
    addresses: Address
    tags: List[str] = []

    # model_config = ConfigDict(
    #     json_encoders={
    #         datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S"),
    #     }
    # )


user = User(
    id=1,
    name="John Doe",
    email="aa@aa.in",
    created_at=datetime(2023, 1, 1, 12, 0, 0),
    addresses=Address(
        street="123, Baker Street",
        city="Mumbai",
        postal_code="400001",
    ),
    tags=["admin", "user"],
    is_active=False,
)


python_dict = user.model_dump()

print("non dict Representation:")
print(user)

print("====" * 10)

print("Python Dictionary Representation:")
print(python_dict)

print("====" * 10)
json_representation = user.model_dump_json()
print("JSON Representation:")
print(json_representation)
