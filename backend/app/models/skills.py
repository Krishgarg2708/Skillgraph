from sqlalchemy.orm import Mapped,mapped_column
from sqlalchemy import String,Text,ForeignKey,Float,Boolean
from .intelligence import Base
class Skill(Base):
    __tablename__="skills"
    id:Mapped[int]=mapped_column(primary_key=True)
    name:Mapped[str]=mapped_column(String(120),index=True)
    slug:Mapped[str]=mapped_column(String(140),unique=True,index=True)
    category:Mapped[str]=mapped_column(String(40),default="other")
    description:Mapped[str]=mapped_column(Text,default="")
    parent_id:Mapped[int|None]=mapped_column(ForeignKey("skills.id"),nullable=True)
class UserSkill(Base):
    __tablename__="user_skills"
    id:Mapped[int]=mapped_column(primary_key=True)
    user_id:Mapped[int]=mapped_column(ForeignKey("users.id"),index=True)
    skill_id:Mapped[int]=mapped_column(ForeignKey("skills.id"),index=True)
    proficiency:Mapped[float]=mapped_column(Float,default=0)
    verified:Mapped[bool]=mapped_column(Boolean,default=False)
