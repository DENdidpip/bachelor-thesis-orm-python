
from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

kniha_osoba = Table(
    "kniha_osoba",
    Base.metadata,
    Column("kniha_id", Integer, ForeignKey("kniha.id"), primary_key=True),
    Column("osoba_id", Integer, ForeignKey("osoba.id"), primary_key=True)
)


class Kniha(Base):
    __tablename__ = "kniha"

    id = Column(Integer, primary_key=True)
    nazov = Column(String(255))

    autori = relationship("Osoba", secondary=kniha_osoba)


class Osoba(Base):
    __tablename__ = "osoba"

    id = Column(Integer, primary_key=True)
    meno = Column(String(255))
