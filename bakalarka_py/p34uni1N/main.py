
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models import Base, Firma, Kniha

engine = create_engine("sqlite:///p34uni1N.db", echo=True)

Base.metadata.create_all(engine)

with Session(engine) as session:
    firma = Firma(
        adresa="Veda",
        publikacie=[
            Kniha(nazov="1984"),
            Kniha(nazov="Animal Farm")
        ]
    )

    session.add(firma)
    session.commit()

with Session(engine) as session:
    firma = session.query(Firma).first()

    print("Firma:", firma.adresa)
    print("Publikacie:", [kniha.nazov for kniha in firma.publikacie])
