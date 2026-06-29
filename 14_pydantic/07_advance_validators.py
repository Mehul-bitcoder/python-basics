from pydantic import BaseModel, field_validator, model_validator


class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name", "last_name")
    def capitalize_names(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized")
        return v


class User(BaseModel):
    email: str

    @field_validator("email")
    def normalize_email(cls, v):
        return v.lower().strip()


# validaton before run the model


class Product(BaseModel):
    price: str

    @field_validator("price", mode="before")
    def parse_price(cls, v):
        return float(v.replace("$", "").strip())


class DateRange(BaseModel):
    start_date: str
    end_date: str

    @model_validator(mode="after")
    def validate_date_range(cls, values):
        if values.start_date >= values.end_date:
            raise ValueError("start_date must be before end_date")
        return values
