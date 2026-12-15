from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import String,Float,JSON,DateTime,Boolean,ForeignKey
from datetime import datetime,timezone
class Base(DeclarativeBase): pass
class IntelligenceRecord(Base):
    __tablename__="intelligence_records"
    id:Mapped[int]=mapped_column(primary_key=True)
    owner_id:Mapped[str]=mapped_column(String(64),index=True)
    kind:Mapped[str]=mapped_column(String(40),index=True)
    payload:Mapped[dict]=mapped_column(JSON,default=dict)
    score:Mapped[float|None]=mapped_column(Float,nullable=True)
    created_at:Mapped[datetime]=mapped_column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
