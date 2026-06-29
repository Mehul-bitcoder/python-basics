from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool


input_data = {"id": 12, "name": "Alice", "is_active": False}


user = User(**input_data)
print(user)
