from sqlalchemy import String,Integer,Numeric
from sqlalchemy.orm import Mapped,mapped_column

from database.connection import Base

class Employee(Base):
    __tablename__ = "employees"

    emp_id : Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    name : Mapped[str] = mapped_column(String,nullable=False)
    department : Mapped[str] = mapped_column(String,nullable=False)
    salary : Mapped[float] = mapped_column(Numeric(10,2),nullable=False)
    