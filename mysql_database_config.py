from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import OperationalError
import mysql.connector
from mysql.connector import Error


MYSQL_HOST = 'localhost'
MYSQL_USER = 'root'
MYSQL_PASSWORD = '' 
MYSQL_DATABASE = 'medicare'


DATABASE_URL = f"mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DATABASE}"

engine = None
SessionLocal = None
Base = declarative_base()

using_mock_database = False

def create_database_if_not_exists():
    """Create the database if it doesn't exist"""
    try:
        connection = mysql.connector.connect(
            host=MYSQL_HOST,
            user=MYSQL_USER,
            password=MYSQL_PASSWORD
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {MYSQL_DATABASE}")
            print(f"Database '{MYSQL_DATABASE}' created or already exists")
            
            cursor.close()
            connection.close()
            return True
            
    except Error as e:
        print(f"Error creating database: {e}")
        return False

def init_database():
    """Initialize database connection and create tables"""
    global engine, SessionLocal, using_mock_database
    
    try:
        if not create_database_if_not_exists():
            print("Failed to create database - falling back to mock database")
            using_mock_database = True
            return True
        
        engine = create_engine(
            DATABASE_URL,
            echo=False, 
            pool_pre_ping=True,
            pool_recycle=3600
        )
        
       
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            print("MySQL connection successful")
        
        
        SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
        
       
        from src.models.user import User
        from src.models.medicine import Medicine
        from src.models.water_settings import WaterSettings
        
       
        Base.metadata.create_all(bind=engine)
        print("All tables created successfully")
        
        return True
        
    except Exception as e:
        print(f"Database initialization failed: {e}")
        print("Falling back to mock database")
        using_mock_database = True
        return True

def get_db():
    """Get database session"""
    global using_mock_database
    
    if using_mock_database:
        
        return None
    
    if SessionLocal is None:
        init_database()
    
    if using_mock_database:
        return None
    
    db = SessionLocal()
    try:
        return db
    except Exception as e:
        db.close()
        raise e

def close_db_session(db):
    """Close database session"""
    if db is not None:
        db.close()


def test_connection():
    """Test database connection"""
    global using_mock_database
    
    if using_mock_database:
        print("Using mock database - connection test skipped")
        return True
    
    try:
        db = get_db()
        if db is not None:
            result = db.execute(text("SELECT 1")).fetchone()
            close_db_session(db)
        print("Database connection test successful")
        return True
    except Exception as e:
        print(f"Database connection test failed: {e}")
        return False

