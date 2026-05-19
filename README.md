# Hospital Management System

A full-stack web application for managing hospital operations including appointment scheduling, prescription management, and user dashboard functionality.

## Features

- **User Authentication**: Role-based login system (Admin, Doctor, Patient)
- **Admin Dashboard**: Manage users, doctors, patients, and appointments
- **Doctor Dashboard**: View appointments, manage prescriptions, update patient notes
- **Patient Dashboard**: Book appointments, view medical history, access prescriptions
- **Appointment Management**: Schedule, confirm, and track appointments
- **Prescription Management**: Create and manage digital prescriptions
- **Responsive UI**: Bootstrap 5 responsive design
- **Real-time Notifications**: Flash messages and alerts
- **MongoDB Integration**: Persistent data storage with MongoDB Atlas
- **Security**: Password hashing with Werkzeug

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: MongoDB Atlas
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **Authentication**: Flask-Login
- **ORM**: PyMongo

## Project Structure

```
Hospital Management System/
├── app.py                          # Main Flask application
├── database.py                     # MongoDB connection setup
├── models.py                       # User model for Flask-Login
├── seed_data.py                    # Database seeding script
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables
├── .gitignore                      # Git ignore file
├── README.md                       # This file
│
├── templates/                      # HTML templates
│   ├── base.html                   # Base template
│   ├── index.html                  # Landing page
│   ├── login.html                  # Login page
│   ├── register.html               # Registration page
│   ├── about.html                  # About page
│   ├── doctors.html                # Doctor listings
│   │
│   ├── admin/                      # Admin templates
│   │   ├── dashboard.html
│   │   ├── users.html
│   │   ├── doctors.html
│   │   ├── patients.html
│   │   ├── appointments.html
│   │   ├── add_doctor.html
│   │   └── edit_doctor.html
│   │
│   ├── doctor/                     # Doctor templates
│   │   ├── dashboard.html
│   │   ├── appointments.html
│   │   ├── prescriptions.html
│   │   ├── add_prescription.html
│   │   └── profile.html
│   │
│   ├── patient/                    # Patient templates
│   │   ├── dashboard.html
│   │   ├── appointments.html
│   │   ├── book_appointment.html
│   │   ├── prescriptions.html
│   │   └── profile.html
│   │
│   └── errors/                     # Error pages
│       ├── 404.html
│       ├── 500.html
│       └── 403.html
│
├── static/                         # Static files
│   ├── css/
│   │   └── style.css               # Custom CSS
│   ├── js/
│   │   └── script.js               # JavaScript functions
│   └── images/                     # Images directory
│
└── venv/                           # Virtual environment (created later)
```

## Installation

### Prerequisites

- Python 3.7+
- MongoDB Atlas account
- pip (Python package manager)

### Step 1: Clone or Download the Project

```bash
cd "Hospital Management system"
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure MongoDB Atlas

1. Create a MongoDB Atlas account at https://www.mongodb.com/cloud/atlas
2. Create a free cluster
3. Get your connection string
4. Update `.env` file with your MongoDB URI

### Step 5: Update Environment Variables

Edit `.env` file:

```env
MONGO_URI=mongodb+srv://username:password@cluster0.mongodb.net/hospital_db?retryWrites=true&w=majority
DB_NAME=hospital_db
SECRET_KEY=your-super-secret-key-change-in-production
FLASK_ENV=development
DEBUG=True
```

### Step 6: Seed Database (Optional)

Load sample data:

```bash
python seed_data.py
```

### Step 7: Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Demo Credentials

### Admin
- **Email**: admin@hospital.com
- **Password**: admin123

### Doctor
- **Email**: sarah.johnson@hospital.com
- **Password**: doctor123

### Patient
- **Email**: alice@example.com
- **Password**: patient123

## Database Collections

### Users
```json
{
  "_id": ObjectId,
  "name": "String",
  "email": "String",
  "password": "String (hashed)",
  "role": "admin|doctor|patient",
  "created_at": DateTime,
  "is_active": Boolean
}
```

### Doctors
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "name": "String",
  "email": "String",
  "specialization": "String",
  "phone": "String",
  "experience": "String",
  "fee": Float,
  "bio": "String",
  "rating": Float,
  "is_active": Boolean,
  "schedule": [Array],
  "created_at": DateTime
}
```

### Patients
```json
{
  "_id": ObjectId,
  "user_id": ObjectId,
  "name": "String",
  "email": "String",
  "phone": "String",
  "dob": "Date",
  "gender": "String",
  "blood_group": "String",
  "address": "String",
  "medical_history": [Array],
  "created_at": DateTime
}
```

### Appointments
```json
{
  "_id": ObjectId,
  "patient_id": ObjectId,
  "doctor_id": ObjectId,
  "patient_name": "String",
  "doctor_name": "String",
  "date": "Date",
  "time_slot": "String",
  "reason": "String",
  "status": "pending|confirmed|completed|cancelled",
  "fee": Float,
  "doctor_notes": "String",
  "created_at": DateTime
}
```

### Prescriptions
```json
{
  "_id": ObjectId,
  "doctor_id": ObjectId,
  "doctor_name": "String",
  "patient_name": "String",
  "diagnosis": "String",
  "medicines": [{name, dosage}],
  "instructions": "String",
  "created_at": DateTime
}
```

## API Endpoints

### Public Endpoints
- `GET /` - Landing page
- `GET /about` - About page
- `GET /doctors` - View all doctors
- `GET /login` - Login page
- `GET /register` - Registration page

### Authentication
- `POST /register` - Create new account
- `POST /login` - User login
- `GET /logout` - User logout

### Admin Endpoints
- `GET /admin` - Admin dashboard
- `GET /admin/users` - Manage users
- `GET /admin/doctors` - Manage doctors
- `POST /admin/doctors/add` - Add new doctor
- `GET /admin/patients` - Manage patients
- `GET /admin/appointments` - Manage appointments

### Doctor Endpoints
- `GET /doctor` - Doctor dashboard
- `GET /doctor/appointments` - View appointments
- `POST /doctor/appointment/update/<id>` - Update appointment
- `GET /doctor/prescriptions` - View prescriptions
- `POST /doctor/prescription/add` - Add prescription
- `GET /doctor/profile` - View profile

### Patient Endpoints
- `GET /patient` - Patient dashboard
- `POST /patient/book-appointment` - Book appointment
- `GET /patient/appointments` - View appointments
- `POST /patient/appointments/cancel/<id>` - Cancel appointment
- `GET /patient/prescriptions` - View prescriptions
- `GET /patient/profile` - View profile

### API Endpoints
- `GET /api/doctors` - Get doctors list (JSON)
- `GET /api/doctor/<id>/slots` - Get available time slots
- `GET /api/stats` - Get statistics (Admin only)

## Error Handling

The application includes comprehensive error handling:

- **404 Not Found**: Page not found error
- **500 Internal Server Error**: Server error page
- **403 Forbidden**: Access denied error
- **Flash Messages**: User-friendly error and success messages
- **Form Validation**: Client and server-side validation

## Deployment

### For Render.com

1. Push code to GitHub
2. Create new Web Service on Render
3. Connect GitHub repository
4. Set environment variables in Render dashboard
5. Deploy

### For Vercel (Serverless)

Use Flask with serverless adapter or Docker container.

### Environment Variables for Production

```env
MONGO_URI=<your-production-mongodb-uri>
DB_NAME=hospital_db
SECRET_KEY=<generate-strong-random-key>
FLASK_ENV=production
DEBUG=False
```

## Security Considerations

1. **Password Hashing**: All passwords are hashed using Werkzeug
2. **CSRF Protection**: Implement Flask-WTF for production
3. **Session Management**: Secure session handling with Flask-Login
4. **Environment Variables**: Sensitive data stored in .env
5. **Input Validation**: All user inputs are validated
6. **MongoDB Injection Prevention**: Using PyMongo with parameterized queries

## Common Issues & Solutions

### MongoDB Connection Error

**Problem**: `NameError: name 'db' is not defined`

**Solution**: 
- Check MongoDB URI in `.env` file
- Verify MongoDB Atlas credentials
- Ensure network access is enabled

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'flask'`

**Solution**:
```bash
pip install -r requirements.txt
```

### Port Already in Use

**Problem**: `Address already in use`

**Solution**:
```bash
# Change port in app.py or use different port
python app.py --port 5001
```

### Static Files Not Loading

**Problem**: CSS/JS not loading

**Solution**:
- Verify `static/` folder exists
- Check file paths in templates
- Clear browser cache (Ctrl+Shift+Del)

## Development Tips

1. **Enable Debug Mode**: Set `DEBUG=True` in `.env`
2. **Use Flask Shell**: `python -c "from app import app; app.app_context().push()"`
3. **Database Debugging**: Use MongoDB Compass for visual DB management
4. **Live Reload**: Use `flask run --reload`

## Contributing

Feel free to fork and submit pull requests.

## License

MIT License - feel free to use this project as needed.

## Support

For issues or questions, please create an issue in the repository.

## Acknowledgments

- Bootstrap 5 for responsive UI
- MongoDB for database
- Flask community

---

**Last Updated**: 2024
**Version**: 1.0.0
