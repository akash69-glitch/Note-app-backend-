from pydantic import BaseModel,EmailStr

class Create_user(BaseModel):
    username:str
    email:EmailStr
    password:str

class User_Response(BaseModel):
    username:str
    email:str

    class Config:
        from_attributes=True