from pydantic import BaseModel,EmailStr
from datetime import datetime

class Create_note(BaseModel):
    title:str
    content:str

class send_note(BaseModel):
    email: EmailStr
    title: str
    content: str

class Get_note(BaseModel):
    id:int
    token:str
    token_type:str

class Note_Response(BaseModel):
    title:str
    content:str
    created_at:datetime

    class Config:
        from_attributes=True