from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped , mapped_column , relationship

from database import Base

class Company(Base):
    __tablename__ = "companys"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(55))
    info: Mapped[str] = mapped_column(String(255))
    address: Mapped[str] = mapped_column(String(150))
    phone_number: Mapped[str] = mapped_column(String(13))


    buildings: Mapped[list["Building"]] = relationship(back_populates="company")

class Building(Base):
    __tablename__ = "buildings"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(55))
    address: Mapped[str] = mapped_column(String(150))
    company_id: Mapped[int] = mapped_column(ForeignKey("companys.id"))
    image: Mapped[str] = mapped_column(String(255))
    sertificate: Mapped[str] = mapped_column(String(255))

    company: Mapped["Company"] = relationship(back_populates="buildings")
