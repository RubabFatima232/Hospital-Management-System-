"""
Database connection module for Hospital Management System
"""

import os
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from dotenv import load_dotenv
from datetime import datetime
from werkzeug.security import generate_password_hash

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME", "hospital_db")

if not MONGO_URI:
    raise Exception("❌ MONGO_URI not found in .env file")

# Global client and db objects
client = None
db = None

def connect_to_mongodb():
    """Establish connection to MongoDB Atlas"""
    global client, db
    
    try:
        client = MongoClient(
            MONGO_URI,
            serverSelectionTimeoutMS=5000,
            connectTimeoutMS=10000,
            socketTimeoutMS=30000,
            retryWrites=True,
            retryReads=True
        )
        
        # Test connection
        client.server_info()
        
        db = client[DB_NAME]
        print(f"✅ Connected to MongoDB Atlas - Database: {DB_NAME}")
        return True
        
    except ConnectionFailure as e:
        print(f"❌ MongoDB connection failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def get_db():
    """Get database instance (for use in routes)"""
    global db
    if db is None:
        if not connect_to_mongodb():
            return None
    return db

def init_db():
    """Initialize database with collections and indexes"""
    database = get_db()
    if database is None:
        print("❌ Cannot initialize database - connection failed")
        return False
    
    try:
        # Create collections if they don't exist
        collections = ['users', 'doctors', 'patients', 'appointments', 'prescriptions']
        existing_collections = database.list_collection_names()
        
        for collection in collections:
            if collection not in existing_collections:
                database.create_collection(collection)
                print(f"✓ Created collection: {collection}")
        
        # Create indexes for better performance
        database.users.create_index('email', unique=True)
        database.users.create_index('role')
        
        database.doctors.create_index('specialization')
        database.doctors.create_index('user_id')
        database.doctors.create_index('is_active')
        
        database.patients.create_index('user_id')
        database.patients.create_index('email')
        
        database.appointments.create_index('doctor_id')
        database.appointments.create_index('patient_id')
        database.appointments.create_index('date')
        database.appointments.create_index('status')
        database.appointments.create_index([('doctor_id', 1), ('date', 1), ('time_slot', 1)])
        
        database.prescriptions.create_index('doctor_id')
        database.prescriptions.create_index('patient_name')
        database.prescriptions.create_index('created_at')
        
        print("✓ Database indexes created successfully")
        
        # Initialize admin user
        init_admin_user(database)
        
        # Initialize sample doctors
        init_sample_doctors(database)
        
        return True
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return False

def init_admin_user(database):
    """Create admin user if not exists"""
    admin_email = os.getenv('ADMIN_EMAIL', 'admin@hospital.com')
    admin_password = os.getenv('ADMIN_PASSWORD', 'Admin@123')
    admin_name = os.getenv('ADMIN_NAME', 'System Administrator')
    
    existing_admin = database.users.find_one({'email': admin_email})
    
    if not existing_admin:
        hashed_password = generate_password_hash(admin_password)
        admin_user = {
            'name': admin_name,
            'email': admin_email,
            'password': hashed_password,
            'role': 'admin',
            'is_active': True,
            'created_at': datetime.utcnow()
        }
        
        database.users.insert_one(admin_user)
        print(f"✓ Admin user created: {admin_email}")
        print(f"  Password: {admin_password}")
        print("  PLEASE CHANGE THIS PASSWORD AFTER FIRST LOGIN!")
    else:
        print("✓ Admin user already exists")

def init_sample_doctors(database):
    """Create sample doctors for testing"""
    sample_doctors = [
        {
            'email': 'dr.smith@hospital.com',
            'name': 'Dr. John Smith',
            'specialization': 'Cardiologist',
            'phone': '+1-555-0101',
            'experience': '15 years',
            'fee': 150.0,
            'bio': 'Experienced cardiologist specializing in heart diseases and preventive cardiology.',
            'rating': 4.8
        },
        {
            'email': 'dr.johnson@hospital.com',
            'name': 'Dr. Sarah Johnson',
            'specialization': 'Neurologist',
            'phone': '+1-555-0102',
            'experience': '12 years',
            'fee': 180.0,
            'bio': 'Neurology specialist with expertise in stroke treatment and brain disorders.',
            'rating': 4.9
        },
        {
            'email': 'dr.williams@hospital.com',
            'name': 'Dr. Michael Williams',
            'specialization': 'Pediatrician',
            'phone': '+1-555-0103',
            'experience': '10 years',
            'fee': 120.0,
            'bio': 'Caring pediatrician dedicated to children\'s health and wellness.',
            'rating': 4.7
        }
    ]
    
    for doctor_data in sample_doctors:
        existing = database.doctors.find_one({'email': doctor_data['email']})
        if not existing:
            # Create user account for doctor
            hashed_password = generate_password_hash('doctor123')
            user_data = {
                'name': doctor_data['name'],
                'email': doctor_data['email'],
                'password': hashed_password,
                'role': 'doctor',
                'is_active': True,
                'created_at': datetime.utcnow()
            }
            user_result = database.users.insert_one(user_data)
            
            # Create doctor profile
            doctor_profile = {
                'user_id': user_result.inserted_id,
                'name': doctor_data['name'],
                'email': doctor_data['email'],
                'specialization': doctor_data['specialization'],
                'phone': doctor_data['phone'],
                'experience': doctor_data['experience'],
                'fee': doctor_data['fee'],
                'bio': doctor_data['bio'],
                'rating': doctor_data['rating'],
                'is_active': True,
                'schedule': ['Monday 9AM-5PM', 'Wednesday 9AM-5PM', 'Friday 9AM-5PM'],
                'created_at': datetime.utcnow()
            }
            database.doctors.insert_one(doctor_profile)
            print(f"✓ Sample doctor created: {doctor_data['name']} ({doctor_data['specialization']})")
            print(f"  Doctor login: {doctor_data['email']} / doctor123")

# Initialize connection on import
connect_to_mongodb()

# Export functions
__all__ = ['get_db', 'init_db', 'db']