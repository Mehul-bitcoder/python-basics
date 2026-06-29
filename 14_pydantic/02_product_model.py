from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True


product_one = Product(id=1, name="Champ glass", price=25.3, in_stock=True)
product_one = Product(id=2, name="Champ bottle", price=103, in_stock=True)

print(product_one)