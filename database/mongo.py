from pymongo import MongoClient
from config import Config
import itertools

_memory_store = {}
_id_counter = itertools.count(1)
USING_MEMORY_DB = False


class MemoryCollection:
    def __init__(self, name):
        self.name = name
        _memory_store.setdefault(name, [])

    @property
    def _data(self):
        return _memory_store[self.name]

    def insert_one(self, doc):
        doc = dict(doc)
        doc["_id"] = next(_id_counter)
        self._data.append(doc)

        class Result:
            inserted_id = doc["_id"]

        return Result()

    def find(self, query=None, *args, **kwargs):
        query = query or {}
        return sorted(
            [d for d in self._data if self._match(d, query)],
            key=lambda x: x.get("_id", 0),
            reverse=True,
        )

    def find_one(self, query=None, *args, **kwargs):
        query = query or {}
        for d in self._data:
            if self._match(d, query):
                return d
        return None

    def update_one(self, query, update, *args, **kwargs):
        doc = self.find_one(query)
        if doc:
            doc.update(update.get("$set", {}))
        return doc

    def delete_one(self, query):
        doc = self.find_one(query)
        if doc:
            self._data.remove(doc)
        return doc

    def count_documents(self, query=None):
        query = query or {}
        return len([d for d in self._data if self._match(d, query)])

    def _match(self, doc, query):
        for k, v in query.items():
            if isinstance(v, dict):
                continue
            if doc.get(k) != v:
                return False
        return True


class MemoryDB:
    def __getitem__(self, name):
        return MemoryCollection(name)


def get_db():
    global USING_MEMORY_DB

    print("=" * 60)
    print("Trying to connect to MongoDB...")
    print("URI:", Config.MONGO_URI)
    print("=" * 60)

    try:
        client = MongoClient(
            Config.MONGO_URI,
            serverSelectionTimeoutMS=5000
        )

        # Force connection
        client.admin.command("ping")

        db = client.get_default_database()

        USING_MEMORY_DB = False

        print("✅ MongoDB Connected Successfully")
        print("Database:", db.name)
        print("=" * 60)

        return db

    except Exception as e:
        USING_MEMORY_DB = True

        print("=" * 60)
        print("❌ MongoDB Connection Failed")
        print(type(e).__name__)
        print(e)
        print("Using Memory Database")
        print("=" * 60)

        return MemoryDB()


db = get_db()