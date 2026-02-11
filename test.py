from pydantic import BaseModel, Field, EmailStr


data = {
    "email": "abc@mail.ru",
    "bio": None,
    "age": 12,
}


class UserSchema(BaseModel):
    email: EmailStr
    bio: str | None = Field(max_length=1000)
    age: int = Field(ge=0, le=130)


print(UserSchema(**data))
