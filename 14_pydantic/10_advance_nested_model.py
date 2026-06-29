from pydantic import BaseModel
from typing import Optional, Union, List


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class Company(BaseModel):
    name: str
    address: Optional[Address] = None  # Forward reference


class Employee(BaseModel):
    id: int
    name: str
    company: Company


class TextContent(BaseModel):
    type: str = "text"
    content: str


class ImageContent(BaseModel):
    type: str = "image"
    url: str
    alt_text: str = None


class Article(BaseModel):
    id: int
    title: str
    sections: list[Union[TextContent, ImageContent]]


## deeply nested model example


class Country(BaseModel):
    name: str
    code: str


class State(BaseModel):
    name: str
    country: Country


class City(BaseModel):
    name: str
    state: State


class AddressV2(BaseModel):
    street: str
    city: City
    postal_code: str


class Organization(BaseModel):
    name: str
    headquarters: AddressV2
    branches: List[AddressV2] = []
