from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import Session
from Person import Base, Person

engine = create_engine("sqlite:///person.db", echo=False)
Base.metadata.create_all(engine)
with Session(engine) as session:
    if session.scalar(select(func.count()).select_from(Person)) == 0:
        session.add_all([
            Person(name="Fero", salary=500.0, married=False),
            Person(name="Fero", salary=1500.0, married=False),
            Person(name="Jano", salary=800.0, married=True),
            Person(name="Peter", salary=2000.0, married=False),
        ])
        session.commit()

with Session(engine) as session:

    # 1. Vsetky osoby
    q = select(Person)
    persons = session.scalars(q).all()
    for p in persons:
        print(p.name, "narodeny=", p.born)
    # 2. Osoby s menom Fero
    q = select(Person).where(Person.name == "Fero")
    persons = session.scalars(q).all()
    for p in persons:
        print(p.name, "zenaty=", p.married, "narodeny=", p.born)

    # 3. Osoby bez datumu narodenia
    q = select(Person).where(Person.born.is_(None))
    persons = session.scalars(q).all()
    for p in persons:
        print(p.name, "narodeny=", p.born)
    # 4. Pocet osob s platom mensim ako 1000
    q = select(func.count()).select_from(Person).where(
        Person.salary < 1000
    )
    count = session.scalar(q)
    print(count)
