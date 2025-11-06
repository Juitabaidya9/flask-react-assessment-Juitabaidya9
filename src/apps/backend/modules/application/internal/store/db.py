from pymongo import MongoClient
from typing import Any


class Db:
    _client = None

    def __init__(self):
        if not Db._client:
            Db._client = MongoClient("mongodb://localhost:27017/")
        self._db = Db._client["assessment_db"]

    def get_collection(self, name: str) -> Any:
        return self._db[name]
