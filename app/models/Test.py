from app.models.BaseModel import Base
from sqlalchemy.orm import Mapped,mapped_column
import uuid
from sqlalchemy.dialects.postgresql import UUID as PUUID


class Test(Base):
    id:Mapped[uuid.UUID]=mapped_column(PUUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    uname:Mapped[str]=mapped_column(nullable=False)