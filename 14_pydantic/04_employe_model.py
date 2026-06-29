from typing import List, Optional
from pydantic import BaseModel, Field


class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="The full name of the employee",
        examples="John Doe",
    )
    department: Optional[str] = "General"
    salary: float = Field(..., ge=10000)
    age: Optional[int]


class User(BaseModel):
    id: int
    email: str = Field(..., regex=r"")
    phoneNumber: str = Field(..., regex=r"")
    age: int = Field(..., ge=0, le=120, description="Age in years")

