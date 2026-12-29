from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.declarative import declared_attr
from typing import Any

class Base(DeclarativeBase):
    id:any
    __name__:str

    @declared_attr
    def __tablename__(self)->str:
        return self.__name__.lower()


    