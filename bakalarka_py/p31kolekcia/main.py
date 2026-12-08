
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from models import Base, Kniha, Autor

engine = create_engine("sqlite:///p31kolekcia.db")

Base.metadata.create_all(engine)


def create():
    k = Kniha(
        id=333,
        nazov="Jazyk C",
        autori=[
            Autor(meno="Kernighan"),
            Autor(meno="Ritchey")
        ]
    )

    persist(k)


def persist(obj):
    with Session(engine) as session:
        try:
            session.add(obj)
            session.commit()
        except Exception as e:
            print(e)
            session.rollback()


if __name__ == "__main__":
    create()
    with Session(engine) as session:
        kniha = session.get(Kniha, 333)
        print(kniha.nazov)
        print([autor.meno for autor in kniha.autori])
