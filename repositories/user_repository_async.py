from sqlalchemy import select

from database.context_async import DbContextAsync
from database.models import UserDb


class UserRepositoryAsync:
    def __init__(self, db_context: DbContextAsync):
        self._db_context = db_context

    async def get_by_id(self, id: int) -> UserDb | None:
        async with self._db_context.session() as session:
            obj = await session.get(UserDb, id)
        return obj

    async def get_all(self, limit: int, offset: int = 0):
        async with self._db_context.session() as session:
            stmt = select(UserDb).limit(limit).offset(offset)
            result = await session.scalars(stmt)
        return result.all()

    async def create(self, obj: UserDb) -> UserDb:
        async with self._db_context.session.begin() as session:
            session.add(obj)
        return obj

    async def update(self, obj: UserDb) -> UserDb:
        async with self._db_context.session.begin() as session:
            merged_obj = await session.merge(obj)
        return merged_obj

    async def delete(self, obj: UserDb) -> None:
        async with self._db_context.session.begin() as session:
            await session.delete(obj)
