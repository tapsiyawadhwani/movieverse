from uuid import UUID

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.dependencies.roles import require_admin
from app.repositories.person_repository import PersonRepository
from app.schemas.person import (
    PersonCreate,
    PersonResponse,
    PersonUpdate,
)
from app.services.person_service import PersonService

router = APIRouter(
    prefix="/people",
    tags=["People"],
)


@router.post(
    "",
    response_model=PersonResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_person(
    request: PersonCreate,
    db: Session = Depends(get_db),
    _: object = Depends(require_admin),
):
    repository = PersonRepository(db)
    service = PersonService(repository)

    return service.create_person(request)


@router.get(
    "",
    response_model=list[PersonResponse],
)
def get_people(
    db: Session = Depends(get_db),
):
    repository = PersonRepository(db)
    service = PersonService(repository)

    return service.get_people()


@router.get(
    "/{person_id}",
    response_model=PersonResponse,
)
def get_person(
    person_id: UUID,
    db: Session = Depends(get_db),
):
    repository = PersonRepository(db)
    service = PersonService(repository)

    return service.get_person(person_id)


@router.put(
    "/{person_id}",
    response_model=PersonResponse,
)
def update_person(
    person_id: UUID,
    request: PersonUpdate,
    db: Session = Depends(get_db),
    _: object = Depends(require_admin),
):
    repository = PersonRepository(db)
    service = PersonService(repository)

    return service.update_person(
        person_id,
        request,
    )


@router.delete(
    "/{person_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_person(
    person_id: UUID,
    db: Session = Depends(get_db),
    _: object = Depends(require_admin),
):
    repository = PersonRepository(db)
    service = PersonService(repository)

    service.delete_person(person_id)