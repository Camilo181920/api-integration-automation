from pydantic import BaseModel, EmailStr


class Company(BaseModel):
    """
    Company information returned by the external API.
    """

    name: str


class User(BaseModel):
    """
    User model returned by the external API.
    """

    id: int
    name: str
    username: str
    email: EmailStr
    company: Company


class Customer(BaseModel):
    """
    Internal customer model after data transformation.
    """

    id: int
    customer_name: str
    email: EmailStr
    company: str
    status: str
