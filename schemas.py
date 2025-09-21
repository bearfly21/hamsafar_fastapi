from pydantic import BaseModel, field_validator, model_validator, EmailStr
from datetime import datetime




class UserCreateSchema(BaseModel):
    username:str
    email:EmailStr
    password:str
    password2:str

    @field_validator("*", mode = "before")
    def empty_value(value):
        if not value:
            raise ValueError("pls fill all datas")
        return value
    
    @model_validator(mode = "before")
    def validate_password(self):
        if self["password"] != self["password2"]:
            raise ValueError("passwords not match")
        return self
    

class UserSchema(BaseModel):
    id:int
    username:str
    email:EmailStr
    created_at:datetime

    trips:list["TripSchema"]
    requests:list["RequestSchemas"]

class UserLoginSchema(BaseModel):
    username:str
    password:str


class TripCreateSchema(BaseModel):
    stand_location:str
    end_location:str
    date:datetime
    seats_available:int
    description:str
    user_id:int

class TripSchema(BaseModel):
    id:int
    stand_location:str
    end_location:str
    date:datetime
    seats_available:int
    description:str
    created_at:datetime
    user_id:int


class RequestCreateSchema(BaseModel):
    stand_location:str
    end_location:str
    date:datetime
    description:str
    user_id:int

class RequestSchemas(BaseModel):
    id:int
    stand_location:str
    end_location:str
    date:datetime
    description:str
    created_at:datetime
    user_id:int
