from pydantic import BaseModel,EmailStr

class login(BaseModel):
    email:EmailStr
    password:str

class logout(BaseModel):
    token:str
    token_type:str

class Token(BaseModel):
    token:str
    token_type:str='Bearer'

    class Config:
        from_attributes=True