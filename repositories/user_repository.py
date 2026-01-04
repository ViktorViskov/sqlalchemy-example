from sqlalchemy import select
from sqlalchemy import update

from database.context import DbContext
from database.models import UserDb


class UserRepository:
    def __init__(self, db_context: DbContext):
        self._db_context = db_context

    def get_by_id(self, id: int) -> UserDb | None:
        with self._db_context.session() as session:
            obj = session.get(UserDb, id)
        return obj

    def get_all(self, limit: int, offset: int = 0):
        with self._db_context.session() as session:
            stmt = select(UserDb).limit(limit).offset(offset)
            result = session.scalars(stmt).all()
        return result

    def create(self, obj: UserDb) -> UserDb:
        with self._db_context.session.begin() as session:
            session.add(obj)
        return obj

    def update(self, obj: UserDb) -> UserDb:
        with self._db_context.session.begin() as session:
            stmt = (
                update(UserDb)
                .where(UserDb.id == obj.id)
                .values(
                    name=obj.name,
                    email=obj.email,
                )
            )
            session.execute(stmt)
        return obj

    def delete(self, obj: UserDb) -> None:
        with self._db_context.session.begin() as session:
            session.delete(obj)
