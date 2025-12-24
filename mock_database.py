
from datetime import datetime
import uuid
import copy


_users = {}
_medicines = {}
_water_settings = {}

class MockDatabase:
    def __init__(self):
        self.users = _users
        self.medicines = _medicines
        self.water_settings = _water_settings
    
    def clear_all(self):
        """Clear all data (for testing)"""
        self.users.clear()
        self.medicines.clear()
        self.water_settings.clear()


class MockCollection:
    def __init__(self, storage_dict):
        self.storage = storage_dict
    
    def insert_one(self, document):
        doc_id = str(uuid.uuid4())
        document['_id'] = doc_id
        self.storage[doc_id] = copy.deepcopy(document)
        return MockInsertResult(doc_id)
    
    def find_one(self, query):
        for doc in self.storage.values():
            if self._matches_query(doc, query):
                return copy.deepcopy(doc)
        return None
    
    def find(self, query):
        results = []
        for doc in self.storage.values():
            if self._matches_query(doc, query):
                results.append(copy.deepcopy(doc))
        return results
    
    def update_one(self, query, update):
        for doc_id, doc in self.storage.items():
            if self._matches_query(doc, query):
                if '$set' in update:
                    doc.update(update['$set'])
                return MockUpdateResult(1)
        return MockUpdateResult(0)
    
    def replace_one(self, query, replacement, upsert=False):
        for doc_id, doc in self.storage.items():
            if self._matches_query(doc, query):
                replacement['_id'] = doc_id
                self.storage[doc_id] = copy.deepcopy(replacement)
                return MockUpdateResult(1)
        
        if upsert:
            new_id = str(uuid.uuid4())
            replacement['_id'] = new_id
            self.storage[new_id] = copy.deepcopy(replacement)
            return MockUpdateResult(0, new_id)
        
        return MockUpdateResult(0)
    
    def create_index(self, *args, **kwargs):
        
        pass
    
    def _matches_query(self, document, query):
        if not query:
            return True
        
        for key, value in query.items():
            if key not in document:
                return False
            if document[key] != value:
                return False
        return True

class MockInsertResult:
    def __init__(self, inserted_id):
        self.inserted_id = inserted_id

class MockUpdateResult:
    def __init__(self, modified_count, upserted_id=None):
        self.modified_count = modified_count
        self.upserted_id = upserted_id

class MockDB:
    def __init__(self):
        self.users = MockCollection(_users)
        self.medicines = MockCollection(_medicines)
        self.water_settings = MockCollection(_water_settings)
        self.notifications = MockCollection({})


mock_db = MockDB()

def get_mock_db():
    return mock_db

