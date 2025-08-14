from pydantic import BaseModel, EmailStr

class RegisterUserDTO(BaseModel):
    username: str
    email: EmailStr
    full_name: str
    password: str
