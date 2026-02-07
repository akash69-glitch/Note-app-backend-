from __future__ import annotations
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,ForeignKey
from app.database import Base
from datetime import datetime
from typing import TYPE_CHECKING
 
if TYPE_CHECKING:
    from app.models import User

class Note(Base):
    __tablename__="notes"

    title:Mapped[str]= mapped_column(String(150))
    content:Mapped[str]
    created_at:Mapped[datetime]

    owner_id: Mapped[int]=mapped_column(ForeignKey('users.id'))
    owner:Mapped["User"]=relationship(back_populates='note')