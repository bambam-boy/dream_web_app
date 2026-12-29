from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy.ext.declarative import declared_attr
from typing import Any
from datetime import datetime

class Base(DeclarativeBase):
    id:Any
    __name__:str

    @declared_attr
    def __tablename__(self)->str:
        return self.__name__.lower()

    created_at:Mapped[datetime]=mapped_column(default=datetime.utcnow)
    updated_at:Mapped[datetime]=mapped_column(default=datetime.utcnow,onupdate=datetime.utcnow)


    