from uuid import UUID

from app.core.exceptions import AppException
from app.models.person import Person
from app.repositories.person_repository import PersonRepository
from app.schemas.person import PersonCreate, PersonUpdate


class PersonService:
    def __init__(self, repository: PersonRepository):
        self.repository = repository

    def create_person(self, request: PersonCreate):
        existing = self.repository.get_by_name(request.full_name)

        if existing:
            raise AppException(
                "Person already exists",
                400,
            )

        person = Person(
            full_name=request.full_name,
            biography=request.biography,
            birth_date=request.birth_date,
            profile_image=request.profile_image,
        )

        return self.repository.create(person)

    def get_people(self):
        return self.repository.get_all()

    def get_person(self, person_id: UUID):
        person = self.repository.get_by_id(person_id)

        if not person:
            raise AppException(
                "Person not found",
                404,
            )

        return person

    def update_person(
        self,
        person_id: UUID,
        request: PersonUpdate,
    ):
        person = self.get_person(person_id)

        if (
            request.full_name
            and request.full_name != person.full_name
        ):
            existing = self.repository.get_by_name(request.full_name)

            if existing:
                raise AppException(
                    "Person already exists",
                    400,
                )

        for field, value in request.model_dump(
            exclude_unset=True
        ).items():
            setattr(person, field, value)

        self.repository.db.commit()
        self.repository.db.refresh(person)

        return person

    def delete_person(self, person_id: UUID):
        person = self.get_person(person_id)

        self.repository.delete(person)