from database.context_async import DbContextAsync
from repositories.user_repository_async import UserRepositoryAsync
from env import DB_CONNECTION_STRING


class CompositionRoot:
    def __init__(self):
        # db
        self._db_context_async = DbContextAsync(DB_CONNECTION_STRING)

        # repositories
        self._user_repository_async = UserRepositoryAsync(self._db_context_async)
