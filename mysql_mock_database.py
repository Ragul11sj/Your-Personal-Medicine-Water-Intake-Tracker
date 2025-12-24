"""
Mock database implementation for testing when MySQL is not available
This provides the same interface as the MySQL models but stores data in memory
"""

import uuid
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
import json


users_data = {}
medicines_data = {}
water_settings_data = {}

class MockUser:
    def __init__(self, name, email, password, age):
        self.id = len(users_data) + 1
        self.user_id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.password_hash = generate_password_hash(password)
        self.age = age
        self.created_at = datetime.utcnow()
        self.is_active = True
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'age': self.age,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'is_active': self.is_active
        }
    
    def save(self):
        users_data[self.user_id] = self
        return self.id
    
    def update(self):
        if self.user_id in users_data:
            users_data[self.user_id] = self
            return True
        return False
    
    @classmethod
    def find_by_email(cls, email):
        for user in users_data.values():
            if user.email == email and user.is_active:
                return user
        return None
    
    @classmethod
    def find_by_user_id(cls, user_id):
        return users_data.get(user_id) if users_data.get(user_id, {}).get('is_active', False) else None
    
    @classmethod
    def get_all_users(cls):
        return [user for user in users_data.values() if user.is_active]
    
    @classmethod
    def authenticate(cls, email, password):
        user = cls.find_by_email(email)
        if user and user.check_password(password):
            return user
        return None

class MockMedicine:
    def __init__(self, user_id, name, timing, before_after_meal='before_meal'):
        self.id = len(medicines_data) + 1
        self.medicine_id = str(uuid.uuid4())
        self.user_id = user_id
        self.name = name
        self.timing = json.dumps(timing) if isinstance(timing, list) else timing
        self.before_after_meal = before_after_meal
        self.is_active = True
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    @property
    def timing_list(self):
        try:
            return json.loads(self.timing) if isinstance(self.timing, str) else self.timing
        except:
            return []
    
    @timing_list.setter
    def timing_list(self, value):
        self.timing = json.dumps(value) if isinstance(value, list) else value
    
    def to_dict(self):
        return {
            'medicine_id': self.medicine_id,
            'user_id': self.user_id,
            'name': self.name,
            'timing': self.timing_list,
            'before_after_meal': self.before_after_meal,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def save(self):
        medicines_data[self.medicine_id] = self
        return self.id
    
    def update(self):
        self.updated_at = datetime.utcnow()
        if self.medicine_id in medicines_data:
            medicines_data[self.medicine_id] = self
            return True
        return False
    
    def delete(self):
        self.is_active = False
        return self.update()
    
    @classmethod
    def find_by_user_id(cls, user_id):
        return [med for med in medicines_data.values() if med.user_id == user_id and med.is_active]
    
    @classmethod
    def find_by_medicine_id(cls, medicine_id):
        med = medicines_data.get(medicine_id)
        return med if med and med.is_active else None
    
    @classmethod
    def get_all_active_medicines(cls):
        return [med for med in medicines_data.values() if med.is_active]
    
    @classmethod
    def find_by_user_and_medicine_id(cls, user_id, medicine_id):
        med = medicines_data.get(medicine_id)
        return med if med and med.user_id == user_id and med.is_active else None

class MockWaterSettings:
    def __init__(self, user_id, interval_minutes=90, start_time='08:00', end_time='22:00'):
        self.id = len(water_settings_data) + 1
        self.user_id = user_id
        self.interval_minutes = interval_minutes
        self.start_time = start_time
        self.end_time = end_time
        self.is_enabled = True
        self.is_paused = False
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
    
    def to_dict(self):
        return {
            'user_id': self.user_id,
            'interval_minutes': self.interval_minutes,
            'start_time': self.start_time,
            'end_time': self.end_time,
            'is_enabled': self.is_enabled,
            'is_paused': self.is_paused,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @staticmethod
    def calculate_interval_by_age(age):
        if age < 18:
            return 60
        elif 18 <= age <= 30:
            return 90
        elif 31 <= age <= 50:
            return 120
        elif 51 <= age <= 65:
            return 150
        else:
            return 180
    
    def save(self):
        water_settings_data[self.user_id] = self
        return self.id
    
    def update(self):
        self.updated_at = datetime.utcnow()
        return self.save()
    
    @classmethod
    def find_by_user_id(cls, user_id):
        return water_settings_data.get(user_id)
    
    @classmethod
    def get_all_enabled_settings(cls):
        return [settings for settings in water_settings_data.values() 
                if settings.is_enabled and not settings.is_paused]
    
    def pause(self):
        self.is_paused = True
        return self.update()
    
    def resume(self):
        self.is_paused = False
        return self.update()
    
    def enable(self):
        self.is_enabled = True
        self.is_paused = False
        return self.update()
    
    def disable(self):
        self.is_enabled = False
        return self.update()

# Mock database class for compatibility
class MockDB:
    @staticmethod
    def create_all():
        print("Mock database initialized - using in-memory storage")
        return True

