
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Kniha(Base):
    __tablename__ = "kniha"

    id = Column(Integer, primary_key=True)
    nazov = Column(String(255))

    autori = relationship(
        "Autor",
        back_populates="kniha",
        cascade="all, delete-orphan"
    )


class Autor(Base):
    __tablename__ = "kniha_autori"

    id = Column(Integer, primary_key=True, autoincrement=True)
    kniha_id = Column(Integer, ForeignKey("kniha.id"))
    meno = Column(String(255))

    kniha = relationship("Kniha", back_populates="autori")
