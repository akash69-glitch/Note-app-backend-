from __future__ import annotations
from sqlalchemy.orm import Mapped,mapped_column,relationship
from app.database import Base
from sqlalchemy import String,Boolean
from typing import List,TYPE_CHECKING

if TYPE_CHECKING:
    from app.models import Note

class User(Base):

    __tablename__='users'

    username:Mapped[str]=mapped_column(String(100))
    email: Mapped[str]=mapped_column(unique=True,)
    password: Mapped[str]=mapped_column(String[255])
    role:Mapped[str]=mapped_column(String(50))
    status: Mapped[bool]=mapped_column(Boolean)

    note:Mapped[List["Note"]]=relationship(back_populates='owner', cascade="all, delete-orphan")