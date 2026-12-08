
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base, Kniha, Firma

engine = create_engine("sqlite:///p33uniN1.db", echo=True)
Base.metadata.create_all(engine)

with Session(engine) as session:
    firma = Firma(adresa="Veda")
    kniha = Kniha(nazov="1984", vydavatel=firma)

    session.add(kniha)
    session.commit()

with Session(engine) as session:
    kniha = session.query(Kniha).first()

    print("Kniha:", kniha.nazov)
    print("Vydavatel:", kniha.vydavatel.adresa)
