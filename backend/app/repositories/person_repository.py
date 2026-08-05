from uuid import UUID

from sqlalchemy.orm import Session

from app.models.person import Person


class PersonRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, person: Person):
        self.db.add(person)
        self.db.commit()
        self.db.refresh(person)
        return person

    def get_all(self):
        return self.db.query(Person).all()

    def get_by_id(self, person_id: UUID):
        return (
            self.db.query(Person)
            .filter(Person.id == person_id)
            .first()
        )

    def get_by_name(self, full_name: str):
        return (
            self.db.query(Person)
            .filter(Person.full_name == full_name)
            .first()
        )

    def delete(self, person: Person):
        self.db.delete(person)
        self.db.commit()