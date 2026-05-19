"""
Seed script for Hospital Management System
Run manually: python seed_data.py
"""

from database import get_db
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random
from bson.objectid import ObjectId

# Initialize database connection
db = get_db()

if db is None:
    print("❌ Failed to connect to database. Please check your MongoDB connection.")
    exit(1)

print("🌱 Seeding database...")

# ---------------- CLEAR DATA ----------------
print("📝 Clearing existing data...")
db.users.delete_many({})
db.doctors.delete_many({})
db.patients.delete_many({})
db.appointments.delete_many({})
db.prescriptions.delete_many({})

print("✅ Existing data cleared")

# ---------------- ADMIN ----------------
admin_id = db.users.insert_one({
    "name": "System Administrator",
    "email": "admin@hospital.com",
    "password": generate_password_hash("admin123"),
    "role": "admin",
    "created_at": datetime.utcnow(),
    "is_active": True
}).inserted_id

print("✅ Admin created: admin@hospital.com / admin123")

# ---------------- DOCTORS ----------------
doctors = []
doctor_specializations = [
    {"name": "Dr. John Smith", "specialization": "Cardiologist", "fee": 150, "experience": "15 years", "phone": "+1-555-0101"},
    {"name": "Dr. Sarah Johnson", "specialization": "Neurologist", "fee": 180, "experience": "12 years", "phone": "+1-555-0102"},
    {"name": "Dr. Michael Williams", "specialization": "Pediatrician", "fee": 120, "experience": "10 years", "phone": "+1-555-0103"},
    {"name": "Dr. Emily Brown", "specialization": "Dermatologist", "fee": 130, "experience": "8 years", "phone": "+1-555-0104"},
    {"name": "Dr. David Lee", "specialization": "Orthopedic", "fee": 160, "experience": "11 years", "phone": "+1-555-0105"},
    {"name": "Dr. Lisa Wilson", "specialization": "Gynecologist", "fee": 140, "experience": "9 years", "phone": "+1-555-0106"},
]

for i, doc_data in enumerate(doctor_specializations):
    user_id = db.users.insert_one({
        "name": doc_data["name"],
        "email": f"doctor{i}@hospital.com",
        "password": generate_password_hash("doctor123"),
        "role": "doctor",
        "created_at": datetime.utcnow(),
        "is_active": True
    }).inserted_id

    doc_id = db.doctors.insert_one({
        "user_id": user_id,
        "name": doc_data["name"],
        "email": f"doctor{i}@hospital.com",
        "specialization": doc_data["specialization"],
        "experience": doc_data["experience"],
        "fee": doc_data["fee"],
        "phone": doc_data["phone"],
        "bio": f"Experienced {doc_data['specialization']} with {doc_data['experience']} of experience.",
        "rating": 4.5 + (i * 0.1),  # Different ratings
        "is_active": True,
        "schedule": ['Monday 9AM-5PM', 'Wednesday 9AM-5PM', 'Friday 9AM-5PM'],
        "created_at": datetime.utcnow()
    }).inserted_id

    doctors.append(str(doc_id))
    print(f"✅ Doctor created: {doc_data['name']} ({doc_data['specialization']}) - doctor{i}@hospital.com / doctor123")

print(f"✅ {len(doctors)} doctors created")

# ---------------- PATIENTS ----------------
patients = []
patient_names = [
    "Alice Johnson", "Bob Smith", "Carol Davis", "David Wilson", "Emma Brown",
    "Frank Miller", "Grace Lee", "Henry Taylor", "Ivy Chen", "Jack Wang"
]

for i in range(10):
    name = patient_names[i] if i < len(patient_names) else f"Patient {i}"
    gender = "Female" if i % 2 == 0 else "Male"
    
    user_id = db.users.insert_one({
        "name": name,
        "email": f"patient{i}@hospital.com",
        "password": generate_password_hash("patient123"),
        "role": "patient",
        "created_at": datetime.utcnow(),
        "is_active": True
    }).inserted_id

    pat_id = db.patients.insert_one({
        "user_id": user_id,
        "name": name,
        "email": f"patient{i}@hospital.com",
        "phone": f"+1-555-{1000 + i}",
        "dob": f"{random.randint(1980, 2010)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        "gender": gender,
        "blood_group": random.choice(["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]),
        "address": f"{random.randint(100, 999)} Main Street, Cityville",
        "medical_history": [],
        "created_at": datetime.utcnow()
    }).inserted_id

    patients.append(str(pat_id))
    print(f"✅ Patient created: {name} - patient{i}@hospital.com / patient123")

print(f"✅ {len(patients)} patients created")

# ---------------- APPOINTMENTS ----------------
print("📅 Creating appointments...")
statuses = ["pending", "confirmed", "completed", "cancelled"]
today = datetime.utcnow().date()

for i in range(30):  # Create 30 appointments
    doctor_id = random.choice(doctors)
    patient_id = random.choice(patients)
    status = random.choice(statuses)
    
    # Generate random date (past and future)
    days_offset = random.randint(-15, 30)
    appointment_date = today + timedelta(days=days_offset)
    date_str = appointment_date.strftime('%Y-%m-%d')
    
    # Generate random time slot (9 AM to 5 PM)
    hour = random.randint(9, 16)
    minute = random.choice(['00', '30'])
    time_slot = f"{hour:02d}:{minute}"
    
    doctor = db.doctors.find_one({"_id": ObjectId(doctor_id)})
    patient = db.patients.find_one({"_id": ObjectId(patient_id)})
    
    if doctor and patient:
        appointment = {
            "doctor_id": doctor_id,
            "doctor_name": doctor["name"],
            "doctor_specialization": doctor["specialization"],
            "patient_id": patient_id,
            "patient_name": patient["name"],
            "patient_email": patient["email"],
            "date": date_str,
            "time_slot": time_slot,
            "reason": random.choice([
                "Routine checkup", "Fever and cough", "Follow-up appointment",
                "Blood pressure check", "Consultation", "Test results review"
            ]),
            "status": status,
            "fee": doctor["fee"],
            "doctor_notes": "Patient reported symptoms" if status == "completed" else "",
            "created_at": datetime.utcnow() - timedelta(days=random.randint(0, 30)),
            "updated_at": datetime.utcnow() if status != "pending" else None
        }
        
        db.appointments.insert_one(appointment)
        
print("✅ Appointments created")

# ---------------- PRESCRIPTIONS ----------------
print("💊 Creating prescriptions...")
# Get completed appointments to add prescriptions
completed_appointments = list(db.appointments.find({"status": "completed"}).limit(15))

for i, appointment in enumerate(completed_appointments):
    medicines = [
        {"name": "Medicine A", "dosage": "1 tablet twice daily", "duration": "7 days"},
        {"name": "Medicine B", "dosage": "1 tablet once daily", "duration": "5 days"},
    ]
    
    prescription = {
        "doctor_id": appointment["doctor_id"],
        "doctor_name": appointment["doctor_name"],
        "appointment_id": str(appointment["_id"]),
        "patient_name": appointment["patient_name"],
        "diagnosis": random.choice([
            "Common cold", "Hypertension", "Seasonal allergies",
            "Mild fever", "Skin rash", "Muscle strain"
        ]),
        "medicines": random.sample(medicines, 1),  # Pick 1 medicine
        "instructions": "Take medication as prescribed. Follow up in 2 weeks if symptoms persist.",
        "created_at": datetime.utcnow() - timedelta(days=random.randint(0, 10))
    }
    
    db.prescriptions.insert_one(prescription)

print(f"✅ {len(completed_appointments)} prescriptions created")

# ---------------- STATISTICS ----------------
print("\n" + "="*50)
print("📊 DATABASE SEEDING COMPLETE!")
print("="*50)
print(f"📈 Statistics:")
print(f"   • Users: {db.users.count_documents({})}")
print(f"   • Doctors: {db.doctors.count_documents({})}")
print(f"   • Patients: {db.patients.count_documents({})}")
print(f"   • Appointments: {db.appointments.count_documents({})}")
print(f"   • Prescriptions: {db.prescriptions.count_documents({})}")
print("\n🔐 Login Credentials:")
print("   Admin:")
print("     Email: admin@hospital.com")
print("     Password: admin123")
print("\n   Doctor (any):")
print("     Email: doctor0@hospital.com (or doctor1@hospital.com, etc.)")
print("     Password: doctor123")
print("\n   Patient (any):")
print("     Email: patient0@hospital.com (or patient1@hospital.com, etc.)")
print("     Password: patient123")
print("="*50)
print("\n🎉 Database seeded successfully!")