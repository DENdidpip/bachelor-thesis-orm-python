
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base, Kniha, Osoba

engine = create_engine("sqlite:///p32uniNN.db", echo=True)
Base.metadata.create_all(engine)

with Session(engine) as session:
    autor1 = Osoba(meno="Kernighan")
    autor2 = Osoba(meno="Ritchey")

    kniha = Kniha(
        nazov="Jazyk C",
        autori=[autor1, autor2]
    )

    session.add(kniha)
    session.commit()

with Session(engine) as session:
    knihy = session.query(Kniha).all()

    for kniha in knihy:
        print("Kniha:", kniha.nazov)
        print("Autori:", [autor.meno for autor in kniha.autori])
