from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from Person import Base, Person

engine = create_engine("sqlite:///person.db", echo=False)
Base.metadata.create_all(engine)

def clear_fero():
    with Session(engine, expire_on_commit=False) as session:
        p = Person(name="Fero")
        session.add(p)
        session.commit()
        person_id = p.id
        session.expunge_all()  # obdobne ako em.clear()
        p2 = session.get(Person, person_id)
        print("p is p2:    ", p is p2)
        print("p == p2:    ", p == p2)

        return person_id


def refresh_fero(person_id):
    with Session(engine) as session:
        p = session.get(Person, person_id)

        print(p.name, p.salary)

        p.salary = 3000.0
        print(p.name, p.salary)

        session.refresh(p)
        print(p.name, p.salary)

def merge_fero(person_id):
    p = Person(id=person_id, name="Fero", salary=333.33)
    with Session(engine, expire_on_commit=False) as session:
        session.begin()
        p2 = session.merge(p)
        session.commit()

        print(p2)
        print("p is p2:    ", p is p2)

def remove_fero(person_id):
    with Session(engine) as session:
        p = session.get(Person, person_id)
        session.delete(p)
        session.commit()


if __name__ == "__main__":
    person_id = clear_fero()
    refresh_fero(person_id)
    merge_fero(person_id)
    remove_fero(person_id)
