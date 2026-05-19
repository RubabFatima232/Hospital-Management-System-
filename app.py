"""
Hospital Management System - Main Application
Flask backend with MongoDB Atlas integration
"""
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from bson.objectid import ObjectId

# Import local modules
from config import config
from database import get_db, init_db
from models import User

# Get environment
env = os.getenv('FLASK_ENV', 'development')
app = Flask(__name__)
app.config.from_object(config[env])

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access this page.'
login_manager.login_message_category = 'warning'

# Initialize database
db = None

@app.before_request
def before_request():
    """Initialize database before first request"""
    global db
    if db is None:
        if init_db():
            db = get_db()
            print("✓ Database ready")
        else:
            print("✗ Database initialization failed!")

@login_manager.user_loader
def load_user(user_id):
    """Load user from database by ID."""
    if db is None:
        return None
    try:
        user_data = db.users.find_one({'_id': ObjectId(user_id)})
        if user_data:
            return User(user_data)
    except Exception as e:
        print(f"Error loading user: {e}")
    return None

# ─────────────────────────────────────────────────────────────
# PUBLIC ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/')
def index():
    """Landing page with hospital info and doctor listings."""
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctors = list(db.doctors.find({'is_active': True}).limit(6))
    
    stats = {
        'doctors': db.doctors.count_documents({}),
        'patients': db.patients.count_documents({}),
        'appointments': db.appointments.count_documents({}),
    }
    
    return render_template('index.html', doctors=doctors, stats=stats)

@app.route('/doctors')
def doctors_list():
    """Public doctor listing with search and filter."""
    if db is None:
        return render_template('errors/500.html'), 500
    
    specialization = request.args.get('specialization', '')
    search = request.args.get('search', '')
    
    query = {'is_active': True}
    if specialization:
        query['specialization'] = specialization
    if search:
        query['$or'] = [
            {'name': {'$regex': search, '$options': 'i'}},
            {'specialization': {'$regex': search, '$options': 'i'}}
        ]
    
    doctors = list(db.doctors.find(query))
    specializations = db.doctors.distinct('specialization')
    return render_template('doctors.html', doctors=doctors,
                           specializations=specializations,
                           current_spec=specialization, search=search)

@app.route('/about')
def about():
    """About page with hospital information."""
    if db is None:
        return render_template('errors/500.html'), 500
    
    stats = {
        'total_doctors': db.doctors.count_documents({}),
        'total_patients': db.patients.count_documents({}),
        'total_appointments': db.appointments.count_documents({}),
        'total_years': 25,
    }
    
    return render_template('about.html', stats=stats)

# ─────────────────────────────────────────────────────────────
# AUTHENTICATION ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration for patients only."""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        phone = request.form.get('phone', '').strip()
        dob = request.form.get('dob', '')
        gender = request.form.get('gender', '')
        
        if not all([name, email, password, phone]):
            flash('All required fields must be filled.', 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return render_template('register.html')
        
        if db.users.find_one({'email': email}):
            flash('Email already registered. Please login.', 'danger')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('register.html')
        
        hashed_pw = generate_password_hash(password)
        user_id = db.users.insert_one({
            'name': name,
            'email': email,
            'password': hashed_pw,
            'role': 'patient',
            'created_at': datetime.utcnow(),
            'is_active': True
        }).inserted_id
        
        db.patients.insert_one({
            'user_id': user_id,
            'name': name,
            'email': email,
            'phone': phone,
            'dob': dob,
            'gender': gender,
            'blood_group': '',
            'address': '',
            'medical_history': [],
            'created_at': datetime.utcnow()
        })
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login."""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        user_data = db.users.find_one({'email': email})
        
        if user_data and check_password_hash(user_data['password'], password):
            if not user_data.get('is_active', True):
                flash('Your account has been deactivated.', 'danger')
                return render_template('login.html')
            
            user = User(user_data)
            login_user(user, remember=True)
            
            next_page = request.args.get('next')
            flash(f'Welcome back, {user.name}!', 'success')
            return redirect(next_page or url_for('dashboard'))
        else:
            flash('Invalid email or password.', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    """User logout."""
    logout_user()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('index'))

# ─────────────────────────────────────────────────────────────
# DASHBOARD ROUTING
# ─────────────────────────────────────────────────────────────

@app.route('/dashboard')
@login_required
def dashboard():
    """Route to appropriate dashboard based on role."""
    if current_user.role == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif current_user.role == 'doctor':
        return redirect(url_for('doctor_dashboard'))
    else:
        return redirect(url_for('patient_dashboard'))

# ─────────────────────────────────────────────────────────────
# ADMIN ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    """Admin dashboard."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    stats = {
        'total_doctors': db.doctors.count_documents({}),
        'total_patients': db.patients.count_documents({}),
        'total_appointments': db.appointments.count_documents({}),
        'pending_appointments': db.appointments.count_documents({'status': 'pending'}),
        'today_appointments': db.appointments.count_documents({
            'date': datetime.utcnow().strftime('%Y-%m-%d')
        }),
    }
    
    doctors = list(db.doctors.find().sort('created_at', -1).limit(5))
    for doctor in doctors:
        doctor['_id'] = str(doctor['_id'])
    
    return render_template('admin/dashboard.html', stats=stats, doctors=doctors)

@app.route('/admin/doctors')
@login_required
def admin_doctors():
    """Manage doctors - list all doctors."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctors = list(db.doctors.find())
    for doctor in doctors:
        doctor['_id'] = str(doctor['_id'])
    
    return render_template('admin/doctors.html', doctors=doctors)

@app.route('/admin/doctors/add', methods=['GET', 'POST'])
@login_required
def admin_add_doctor():
    """Add a new doctor."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        specialization = request.form.get('specialization', '')
        phone = request.form.get('phone', '')
        experience = request.form.get('experience', '')
        fee = request.form.get('fee', '0')
        bio = request.form.get('bio', '')
        is_active = request.form.get('is_active') == 'on'
        
        if not all([name, email, password, specialization, phone]):
            flash('All required fields must be filled.', 'danger')
            return render_template('admin/add_doctor.html')
        
        if db.users.find_one({'email': email}):
            flash('Email already exists.', 'danger')
            return render_template('admin/add_doctor.html')
        
        if len(password) < 6:
            flash('Password must be at least 6 characters.', 'danger')
            return render_template('admin/add_doctor.html')
        
        hashed_pw = generate_password_hash(password)
        user_id = db.users.insert_one({
            'name': name,
            'email': email,
            'password': hashed_pw,
            'role': 'doctor',
            'created_at': datetime.utcnow(),
            'is_active': is_active
        }).inserted_id
        
        db.doctors.insert_one({
            'user_id': user_id,
            'name': name,
            'email': email,
            'specialization': specialization,
            'phone': phone,
            'experience': experience,
            'fee': float(fee),
            'bio': bio,
            'rating': 4.5,
            'is_active': is_active,
            'schedule': ['Monday 9AM-5PM', 'Wednesday 9AM-5PM', 'Friday 9AM-5PM'],
            'created_at': datetime.utcnow()
        })
        
        flash(f'Dr. {name} added successfully! Password: {password}', 'success')
        return redirect(url_for('admin_doctors'))
    
    return render_template('admin/add_doctor.html')

@app.route('/admin/doctors/edit/<doctor_id>', methods=['GET', 'POST'])
@login_required
def admin_edit_doctor(doctor_id):
    """Edit doctor details."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'_id': ObjectId(doctor_id)})
    if not doctor:
        flash('Doctor not found.', 'danger')
        return redirect(url_for('admin_doctors'))
    
    if request.method == 'POST':
        update_data = {
            'name': request.form.get('name', '').strip(),
            'specialization': request.form.get('specialization', ''),
            'phone': request.form.get('phone', ''),
            'experience': request.form.get('experience', ''),
            'fee': float(request.form.get('fee', '0')),
            'bio': request.form.get('bio', ''),
            'is_active': request.form.get('is_active') == 'on'
        }
        db.doctors.update_one({'_id': ObjectId(doctor_id)}, {'$set': update_data})
        
        db.users.update_one(
            {'_id': doctor['user_id']}, 
            {'$set': {'name': update_data['name'], 'is_active': update_data['is_active']}}
        )
        
        flash('Doctor updated successfully.', 'success')
        return redirect(url_for('admin_doctors'))
    
    doctor['_id'] = str(doctor['_id'])
    return render_template('admin/edit_doctor.html', doctor=doctor)

@app.route('/admin/doctors/delete/<doctor_id>', methods=['POST'])
@login_required
def admin_delete_doctor(doctor_id):
    """Delete a doctor."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        flash('Database error.', 'danger')
        return redirect(url_for('admin_doctors'))
    
    doctor = db.doctors.find_one({'_id': ObjectId(doctor_id)})
    if doctor:
        db.users.delete_one({'_id': doctor['user_id']})
        db.doctors.delete_one({'_id': ObjectId(doctor_id)})
        flash('Doctor deleted successfully.', 'success')
    else:
        flash('Doctor not found.', 'danger')
    
    return redirect(url_for('admin_doctors'))

@app.route('/admin/patients')
@login_required
def admin_patients():
    """Manage patients - list all patients."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patients = list(db.patients.find())
    for patient in patients:
        patient['_id'] = str(patient['_id'])
    
    return render_template('admin/patients.html', patients=patients)

@app.route('/admin/patients/delete/<patient_id>', methods=['POST'])
@login_required
def admin_delete_patient(patient_id):
    """Delete a patient."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        flash('Database error.', 'danger')
        return redirect(url_for('admin_patients'))
    
    patient = db.patients.find_one({'_id': ObjectId(patient_id)})
    if patient:
        db.users.delete_one({'_id': patient['user_id']})
        db.patients.delete_one({'_id': ObjectId(patient_id)})
        flash('Patient deleted successfully.', 'success')
    else:
        flash('Patient not found.', 'danger')
    
    return redirect(url_for('admin_patients'))

@app.route('/admin/appointments')
@login_required
def admin_appointments():
    """Manage all appointments."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    status_filter = request.args.get('status', '')
    query = {}
    if status_filter:
        query['status'] = status_filter
    
    appointments = list(db.appointments.find(query).sort('date', -1))
    for appointment in appointments:
        appointment['_id'] = str(appointment['_id'])
    
    return render_template('admin/appointments.html', 
                         appointments=appointments, 
                         status_filter=status_filter)

@app.route('/admin/appointments/update/<appointment_id>', methods=['POST'])
@login_required
def admin_update_appointment(appointment_id):
    """Update appointment status."""
    if current_user.role != 'admin':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        flash('Database error.', 'danger')
        return redirect(url_for('admin_appointments'))
    
    status = request.form.get('status')
    db.appointments.update_one(
        {'_id': ObjectId(appointment_id)},
        {'$set': {'status': status, 'updated_at': datetime.utcnow()}}
    )
    flash('Appointment status updated.', 'success')
    return redirect(url_for('admin_appointments'))

# ─────────────────────────────────────────────────────────────
# DOCTOR ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/doctor/dashboard')
@login_required
def doctor_dashboard():
    """Doctor dashboard."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    if not doctor:
        flash('Doctor profile not found.', 'danger')
        return redirect(url_for('logout'))
    
    appointments = list(db.appointments.find({
        'doctor_id': str(doctor['_id'])
    }).sort('date', -1))
    
    # Calculate statistics
    total_appointments = len(appointments)
    pending_appointments = len([a for a in appointments if a.get('status') == 'pending'])
    confirmed_appointments = len([a for a in appointments if a.get('status') == 'confirmed'])
    completed_appointments = len([a for a in appointments if a.get('status') == 'completed'])
    cancelled_appointments = len([a for a in appointments if a.get('status') == 'cancelled'])
    
    stats = {
        'total': total_appointments,
        'pending': pending_appointments,
        'confirmed': confirmed_appointments,
        'completed': completed_appointments,
        'cancelled': cancelled_appointments
    }
    
    # Get today's appointments
    today = datetime.utcnow().strftime('%Y-%m-%d')
    today_appointments = [a for a in appointments if a.get('date') == today]
    
    # Get recent appointments (last 10)
    recent_appointments = appointments[:10]
    
    for appointment in recent_appointments:
        appointment['_id'] = str(appointment['_id'])
    
    doctor['_id'] = str(doctor['_id'])
    
    return render_template('doctor/dashboard.html', 
                         doctor=doctor, 
                         appointments=recent_appointments,
                         today_appointments=today_appointments,
                         stats=stats)

@app.route('/doctor/appointments')
@login_required
def doctor_appointments():
    """Doctor's appointments."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    appointments = list(db.appointments.find({
        'doctor_id': str(doctor['_id'])
    }).sort('date', -1))
    
    for appointment in appointments:
        appointment['_id'] = str(appointment['_id'])
    
    return render_template('doctor/appointments.html', appointments=appointments, doctor=doctor)

@app.route('/doctor/update-appointment/<appointment_id>', methods=['POST'])
@login_required
def doctor_update_appointment(appointment_id):
    """Update appointment status and add notes."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        flash('Database error.', 'danger')
        return redirect(url_for('doctor_appointments'))
    
    status = request.form.get('status')
    notes = request.form.get('notes', '')
    
    db.appointments.update_one(
        {'_id': ObjectId(appointment_id)},
        {'$set': {'status': status, 'doctor_notes': notes, 'updated_at': datetime.utcnow()}}
    )
    flash('Appointment updated successfully.', 'success')
    return redirect(url_for('doctor_appointments'))

@app.route('/doctor/profile', methods=['GET', 'POST'])
@login_required
def doctor_profile():
    """Doctor profile."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    
    if request.method == 'POST':
        update_data = {
            'phone': request.form.get('phone', ''),
            'bio': request.form.get('bio', ''),
            'fee': float(request.form.get('fee', 0))
        }
        db.doctors.update_one({'_id': doctor['_id']}, {'$set': update_data})
        flash('Profile updated.', 'success')
        return redirect(url_for('doctor_profile'))
    
    doctor['_id'] = str(doctor['_id'])
    return render_template('doctor/profile.html', doctor=doctor)

@app.route('/doctor/prescriptions')
@login_required
def doctor_prescriptions_list():
    """Doctor view all prescriptions."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    prescriptions = list(db.prescriptions.find({
        'doctor_id': str(doctor['_id'])
    }).sort('created_at', -1))
    
    for prescription in prescriptions:
        prescription['_id'] = str(prescription['_id'])
    
    return render_template('doctor/prescriptions.html', prescriptions=prescriptions, doctor=doctor)

@app.route('/doctor/add-prescription', methods=['GET', 'POST'])
@login_required
def doctor_add_prescription():
    """Add a new prescription."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    
    if request.method == 'POST':
        patient_name = request.form.get('patient_name')
        diagnosis = request.form.get('diagnosis')
        medicines = request.form.getlist('medicine[]')
        dosages = request.form.getlist('dosage[]')
        instructions = request.form.get('instructions')
        
        medicine_list = []
        for i in range(len(medicines)):
            if medicines[i]:
                medicine_list.append({
                    'name': medicines[i],
                    'dosage': dosages[i] if i < len(dosages) else '',
                })
        
        db.prescriptions.insert_one({
            'doctor_id': str(doctor['_id']),
            'doctor_name': doctor['name'],
            'patient_name': patient_name,
            'diagnosis': diagnosis,
            'medicines': medicine_list,
            'instructions': instructions,
            'created_at': datetime.utcnow()
        })
        
        flash('Prescription added successfully!', 'success')
        return redirect(url_for('doctor_prescriptions_list'))
    
    # Get doctor's patients
    patients = db.appointments.distinct('patient_name', {'doctor_id': str(doctor['_id'])})
    
    return render_template('doctor/add_prescription.html', doctor=doctor, patients=patients)

@app.route('/doctor/edit-prescription/<prescription_id>', methods=['GET', 'POST'])
@login_required
def doctor_edit_prescription(prescription_id):
    """Edit an existing prescription."""
    if current_user.role != 'doctor':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    prescription = db.prescriptions.find_one({'_id': ObjectId(prescription_id)})
    if not prescription:
        flash('Prescription not found.', 'danger')
        return redirect(url_for('doctor_prescriptions_list'))
    
    doctor = db.doctors.find_one({'user_id': ObjectId(current_user.id)})
    
    if request.method == 'POST':
        update_data = {
            'diagnosis': request.form.get('diagnosis'),
            'instructions': request.form.get('instructions'),
            'updated_at': datetime.utcnow()
        }
        
        # Update medicines
        medicines = request.form.getlist('medicine[]')
        dosages = request.form.getlist('dosage[]')
        medicine_list = []
        for i in range(len(medicines)):
            if medicines[i]:
                medicine_list.append({
                    'name': medicines[i],
                    'dosage': dosages[i] if i < len(dosages) else '',
                })
        update_data['medicines'] = medicine_list
        
        db.prescriptions.update_one(
            {'_id': ObjectId(prescription_id)},
            {'$set': update_data}
        )
        
        flash('Prescription updated successfully!', 'success')
        return redirect(url_for('doctor_prescriptions_list'))
    
    prescription['_id'] = str(prescription['_id'])
    return render_template('doctor/edit_prescription.html', prescription=prescription, doctor=doctor)

# ─────────────────────────────────────────────────────────────
# PATIENT ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/patient/dashboard')
@login_required
def patient_dashboard():
    """Patient dashboard."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    appointments = list(db.appointments.find({
        'patient_id': str(patient['_id'])
    }).sort('date', -1))
    
    total_appointments = len(appointments)
    pending_appointments = len([a for a in appointments if a.get('status') == 'pending'])
    completed_appointments = len([a for a in appointments if a.get('status') == 'completed'])
    cancelled_appointments = len([a for a in appointments if a.get('status') == 'cancelled'])
    
    stats = {
        'total': total_appointments,
        'pending': pending_appointments,
        'completed': completed_appointments,
        'cancelled': cancelled_appointments
    }
    
    recent_appointments = appointments[:5]
    for appointment in recent_appointments:
        appointment['_id'] = str(appointment['_id'])
    
    patient['_id'] = str(patient['_id'])
    
    return render_template('patient/dashboard.html', 
                         patient=patient, 
                         appointments=recent_appointments,
                         stats=stats)

@app.route('/patient/book-appointment', methods=['GET', 'POST'])
@login_required
def book_appointment():
    """Book an appointment."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    
    if request.method == 'POST':
        doctor_id = request.form.get('doctor_id')
        date = request.form.get('date')
        time_slot = request.form.get('time_slot')
        reason = request.form.get('reason', '')
        
        try:
            appt_date = datetime.strptime(date, '%Y-%m-%d')
            if appt_date.date() < datetime.utcnow().date():
                flash('Cannot book appointment in the past.', 'danger')
                return redirect(url_for('book_appointment'))
        except ValueError:
            flash('Invalid date format.', 'danger')
            return redirect(url_for('book_appointment'))
        
        existing = db.appointments.find_one({
            'doctor_id': doctor_id,
            'date': date,
            'time_slot': time_slot,
            'status': {'$nin': ['cancelled']}
        })
        if existing:
            flash('This time slot is already booked.', 'warning')
            return redirect(url_for('book_appointment'))
        
        doctor = db.doctors.find_one({'_id': ObjectId(doctor_id)})
        
        db.appointments.insert_one({
            'patient_id': str(patient['_id']),
            'patient_name': patient['name'],
            'patient_email': patient['email'],
            'doctor_id': doctor_id,
            'doctor_name': doctor['name'],
            'doctor_specialization': doctor['specialization'],
            'date': date,
            'time_slot': time_slot,
            'reason': reason,
            'status': 'pending',
            'fee': doctor.get('fee', 0),
            'doctor_notes': '',
            'created_at': datetime.utcnow()
        })
        
        flash('Appointment booked successfully!', 'success')
        return redirect(url_for('patient_appointments'))
    
    # GET request - prepare the form
    doctors = list(db.doctors.find({'is_active': True}))
    
    # Create a clean list with only JSON-serializable data
    doctors_for_template = []
    for doctor in doctors:
        doctor_dict = {
            '_id': str(doctor['_id']),
            'name': doctor.get('name', ''),
            'specialization': doctor.get('specialization', ''),
            'fee': doctor.get('fee', 0),
            'experience': doctor.get('experience', ''),
            'rating': doctor.get('rating', 0),
            'phone': doctor.get('phone', ''),
            'bio': doctor.get('bio', '')
        }
        doctors_for_template.append(doctor_dict)
    
    time_slots = [f'{h:02d}:{m}' for h in range(9, 18) for m in ['00', '30']]
    
    from datetime import date
    current_date = date.today().isoformat()
    
    return render_template('patient/book-appointment.html', 
                         doctors=doctors_for_template, 
                         time_slots=time_slots, 
                         patient=patient,
                         current_date=current_date)

@app.route('/patient/appointments')
@login_required
def patient_appointments():
    """Patient appointments."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    appointments = list(db.appointments.find({
        'patient_id': str(patient['_id'])
    }).sort('date', -1))
    
    for appointment in appointments:
        appointment['_id'] = str(appointment['_id'])
    
    return render_template('patient/appointments.html', appointments=appointments, patient=patient)

@app.route('/patient/appointments/cancel/<appointment_id>', methods=['POST'])
@login_required
def cancel_appointment(appointment_id):
    """Cancel an appointment."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        flash('Database error.', 'danger')
        return redirect(url_for('patient_appointments'))
    
    db.appointments.update_one(
        {'_id': ObjectId(appointment_id)},
        {'$set': {'status': 'cancelled', 'updated_at': datetime.utcnow()}}
    )
    flash('Appointment cancelled successfully.', 'info')
    return redirect(url_for('patient_appointments'))

@app.route('/patient/profile', methods=['GET', 'POST'])
@login_required
def patient_profile():
    """Patient profile."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    
    if request.method == 'POST':
        update_data = {
            'phone': request.form.get('phone', ''),
            'address': request.form.get('address', ''),
            'blood_group': request.form.get('blood_group', '')
        }
        db.patients.update_one({'_id': patient['_id']}, {'$set': update_data})
        flash('Profile updated successfully.', 'success')
        return redirect(url_for('patient_profile'))
    
    patient['_id'] = str(patient['_id'])
    return render_template('patient/profile.html', patient=patient)

# ─────────────────────────────────────────────────────────────
# PATIENT PRESCRIPTION ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/patient/prescriptions')
@login_required
def patient_prescriptions():
    """View patient prescriptions."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    prescriptions = list(db.prescriptions.find({
        'patient_name': patient['name']
    }).sort('created_at', -1))
    
    for prescription in prescriptions:
        prescription['_id'] = str(prescription['_id'])
    
    return render_template('patient/prescriptions.html', prescriptions=prescriptions, patient=patient)

@app.route('/patient/prescription/<prescription_id>')
@login_required
def view_prescription(prescription_id):
    """View a single prescription."""
    if current_user.role != 'patient':
        flash('Access denied.', 'danger')
        return redirect(url_for('dashboard'))
    
    if db is None:
        return render_template('errors/500.html'), 500
    
    prescription = db.prescriptions.find_one({'_id': ObjectId(prescription_id)})
    if not prescription:
        flash('Prescription not found.', 'danger')
        return redirect(url_for('patient_prescriptions'))
    
    # Verify this prescription belongs to the logged-in patient
    patient = db.patients.find_one({'user_id': ObjectId(current_user.id)})
    if prescription['patient_name'] != patient['name']:
        flash('Access denied.', 'danger')
        return redirect(url_for('patient_prescriptions'))
    
    prescription['_id'] = str(prescription['_id'])
    
    return render_template('patient/view_prescription.html', prescription=prescription, patient=patient)

# ─────────────────────────────────────────────────────────────
# API ROUTES
# ─────────────────────────────────────────────────────────────

@app.route('/api/doctors')
def api_doctors():
    """API endpoint to get doctors list."""
    if db is None:
        return jsonify({'error': 'Database not available'}), 500
    
    specialization = request.args.get('specialization', '')
    query = {'is_active': True}
    if specialization:
        query['specialization'] = specialization
    
    doctors = list(db.doctors.find(query))
    for doctor in doctors:
        doctor['_id'] = str(doctor['_id'])
    
    return jsonify(doctors)

@app.route('/api/doctor/<doctor_id>/slots')
def api_doctor_slots(doctor_id):
    """Get available slots for a doctor on a date."""
    if db is None:
        return jsonify({'error': 'Database not available'}), 500
    
    date = request.args.get('date', '')
    if not date:
        return jsonify([])
    
    booked = db.appointments.find({
        'doctor_id': doctor_id,
        'date': date,
        'status': {'$nin': ['cancelled']}
    }, {'time_slot': 1})
    
    booked_slots = {b['time_slot'] for b in booked}
    all_slots = [f'{h:02d}:{m}' for h in range(9, 18) for m in ['00', '30']]
    available = [s for s in all_slots if s not in booked_slots]
    
    return jsonify(available)

# ─────────────────────────────────────────────────────────────
# ERROR HANDLERS
# ─────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return render_template('errors/404.html'), 404

@app.errorhandler(500)
def server_error(e):
    return render_template('errors/500.html'), 500

# ─────────────────────────────────────────────────────────────
# TEMPLATE FILTERS
# ─────────────────────────────────────────────────────────────

@app.template_filter('format_date')
def format_date(date_str):
    """Format date string for display."""
    try:
        dt = datetime.strptime(date_str, '%Y-%m-%d')
        return dt.strftime('%B %d, %Y')
    except Exception:
        return date_str

@app.template_filter('format_datetime')
def format_datetime(dt):
    """Format datetime object."""
    if isinstance(dt, datetime):
        return dt.strftime('%b %d, %Y at %I:%M %p')
    return str(dt)

# ─────────────────────────────────────────────────────────────
# MAIN ENTRY POINT
# ─────────────────────────────────────────────────────────────

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True') == 'True'
    app.run(debug=debug, host='0.0.0.0', port=port)