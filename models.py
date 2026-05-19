"""
User model for Flask-Login integration.
"""

from flask_login import UserMixin
from bson import ObjectId
from datetime import datetime


class User(UserMixin):
    """User model wrapping MongoDB document."""
    
    def __init__(self, user_data: dict):
        self.id = str(user_data.get('_id'))
        self.name = user_data.get('name', '')
        self.email = user_data.get('email', '')
        self.role = user_data.get('role', 'patient')
        self.is_active_account = user_data.get('is_active', True)
        self.password = user_data.get('password', '')
        self.created_at = user_data.get('created_at', datetime.utcnow())
    
    def get_id(self):
        """Return user ID as string (required by Flask-Login)"""
        return self.id
    
    @property
    def is_active(self):
        """Return True if user account is active (required by Flask-Login)"""
        return self.is_active_account
    
    @property
    def is_authenticated(self):
        """Return True (required by Flask-Login)"""
        return True
    
    @property
    def is_anonymous(self):
        """Return False (required by Flask-Login)"""
        return False
    
    @property
    def is_admin(self):
        """Check if user has admin role"""
        return self.role == 'admin'
    
    @property
    def is_doctor(self):
        """Check if user has doctor role"""
        return self.role == 'doctor'
    
    @property
    def is_patient(self):
        """Check if user has patient role"""
        return self.role == 'patient'
    
    def to_dict(self):
        """Convert user object to dictionary"""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'is_active': self.is_active_account,
            'created_at': self.created_at
        }
    
    def __repr__(self):
        return f'<User {self.email} ({self.role})>'


class Doctor:
    """Doctor model for database operations"""
    
    def __init__(self, doctor_data: dict):
        self.id = str(doctor_data.get('_id'))
        self.user_id = str(doctor_data.get('user_id'))
        self.name = doctor_data.get('name', '')
        self.email = doctor_data.get('email', '')
        self.specialization = doctor_data.get('specialization', '')
        self.phone = doctor_data.get('phone', '')
        self.experience = doctor_data.get('experience', '')
        self.fee = doctor_data.get('fee', 0)
        self.bio = doctor_data.get('bio', '')
        self.rating = doctor_data.get('rating', 4.5)
        self.is_active = doctor_data.get('is_active', True)
        self.schedule = doctor_data.get('schedule', [])
        self.created_at = doctor_data.get('created_at', datetime.utcnow())
    
    def to_dict(self):
        """Convert doctor to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'specialization': self.specialization,
            'phone': self.phone,
            'experience': self.experience,
            'fee': self.fee,
            'bio': self.bio,
            'rating': self.rating,
            'is_active': self.is_active,
            'schedule': self.schedule,
            'created_at': self.created_at
        }


class Patient:
    """Patient model for database operations"""
    
    def __init__(self, patient_data: dict):
        self.id = str(patient_data.get('_id'))
        self.user_id = str(patient_data.get('user_id'))
        self.name = patient_data.get('name', '')
        self.email = patient_data.get('email', '')
        self.phone = patient_data.get('phone', '')
        self.dob = patient_data.get('dob', '')
        self.gender = patient_data.get('gender', '')
        self.blood_group = patient_data.get('blood_group', '')
        self.address = patient_data.get('address', '')
        self.medical_history = patient_data.get('medical_history', [])
        self.created_at = patient_data.get('created_at', datetime.utcnow())
    
    def to_dict(self):
        """Convert patient to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'dob': self.dob,
            'gender': self.gender,
            'blood_group': self.blood_group,
            'address': self.address,
            'medical_history': self.medical_history,
            'created_at': self.created_at
        }


class Appointment:
    """Appointment model for database operations"""
    
    def __init__(self, appointment_data: dict):
        self.id = str(appointment_data.get('_id'))
        self.patient_id = appointment_data.get('patient_id')
        self.patient_name = appointment_data.get('patient_name')
        self.patient_email = appointment_data.get('patient_email')
        self.doctor_id = appointment_data.get('doctor_id')
        self.doctor_name = appointment_data.get('doctor_name')
        self.doctor_specialization = appointment_data.get('doctor_specialization')
        self.date = appointment_data.get('date')
        self.time_slot = appointment_data.get('time_slot')
        self.reason = appointment_data.get('reason', '')
        self.status = appointment_data.get('status', 'pending')
        self.fee = appointment_data.get('fee', 0)
        self.doctor_notes = appointment_data.get('doctor_notes', '')
        self.created_at = appointment_data.get('created_at', datetime.utcnow())
        self.updated_at = appointment_data.get('updated_at')
    
    def to_dict(self):
        """Convert appointment to dictionary"""
        return {
            'id': self.id,
            'patient_id': self.patient_id,
            'patient_name': self.patient_name,
            'patient_email': self.patient_email,
            'doctor_id': self.doctor_id,
            'doctor_name': self.doctor_name,
            'doctor_specialization': self.doctor_specialization,
            'date': self.date,
            'time_slot': self.time_slot,
            'reason': self.reason,
            'status': self.status,
            'fee': self.fee,
            'doctor_notes': self.doctor_notes,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }


class Prescription:
    """Prescription model for database operations"""
    
    def __init__(self, prescription_data: dict):
        self.id = str(prescription_data.get('_id'))
        self.doctor_id = prescription_data.get('doctor_id')
        self.doctor_name = prescription_data.get('doctor_name')
        self.appointment_id = prescription_data.get('appointment_id')
        self.patient_name = prescription_data.get('patient_name')
        self.diagnosis = prescription_data.get('diagnosis')
        self.medicines = prescription_data.get('medicines', [])
        self.instructions = prescription_data.get('instructions', '')
        self.created_at = prescription_data.get('created_at', datetime.utcnow())
    
    def to_dict(self):
        """Convert prescription to dictionary"""
        return {
            'id': self.id,
            'doctor_id': self.doctor_id,
            'doctor_name': self.doctor_name,
            'appointment_id': self.appointment_id,
            'patient_name': self.patient_name,
            'diagnosis': self.diagnosis,
            'medicines': self.medicines,
            'instructions': self.instructions,
            'created_at': self.created_at
        }