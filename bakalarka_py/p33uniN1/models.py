
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Firma(Base):
    __tablename__ = "firma"

    id = Column(Integer, primary_key=True)
    adresa = Column(String(255))


class Kniha(Base):
    __tablename__ = "kniha"

    id = Column(Integer, primary_key=True)
    nazov = Column(String(255))
    vydavatel_id = Column(Integer, ForeignKey("firma.id"))

    vydavatel = relationship("Firma")
