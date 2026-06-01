# 🏥 Hospital Management System

A comprehensive web-based hospital management system built with Flask and MongoDB, featuring role-based access control (Admin, Doctor, Patient), appointment scheduling, and e-prescription management.

## 📋 Overview

This system provides a complete digital solution for hospitals to manage:
- **Patient Management**: Registration, profiles, medical history
- **Doctor Management**: Doctor directory, specializations, scheduling
- **Appointment System**: Online booking, scheduling, status tracking
- **Prescription Management**: Digital prescriptions with doctor notes
- **Admin Dashboard**: System statistics, user management, oversight

---

## ✨ Key Features

### 🌐 Public Features
- Landing page with hospital overview and statistics
- Browse doctors directory with filtering by specialization
- Doctor profiles with ratings, qualifications, and consultation fees
- About and contact information pages
- Responsive design for all devices

### 🔐 Authentication & Security
- User registration and login system
- Email-based authentication
- Secure password hashing (Werkzeug)
- Session management with CSRF protection
- Role-based access control (Admin/Doctor/Patient)

### 👨‍⚕️ Doctor Dashboard
- View scheduled appointments
- Add and manage prescriptions
- Patient consultation records
- Profile management
- Appointment scheduling

### 🤝 Patient Dashboard
- Book appointments with doctors
- View appointment history and status
- Access prescriptions
- Update personal profile
- Medical history tracking

### 🛠️ Admin Dashboard
- System statistics (users, doctors, patients, appointments)
- User management (activate/deactivate)
- Doctor management (add, edit, delete)
- Patient management and records
- Appointment tracking and status updates
- Complete audit trail

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Flask 2.3.3 |
| Database | MongoDB Atlas |
| Frontend | HTML5, CSS3, JavaScript |
| Authentication | Flask-Login |
| Forms | Flask-WTF, WTForms |
| Database Driver | PyMongo |
| Password Security | Werkzeug |

---

## 📁 Project Structure

```
Hospital Management System/
├── app.py                    # Main Flask application
├── database.py              # MongoDB connection setup
├── models.py                # User data models
├── config.py                # Configuration settings
├── seed_data.py             # Demo data loader
├── requirements.txt         # Python dependencies
├── run.bat                  # Windows launcher script
├── .env                     # Environment variables (MongoDB URI)
│
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Home page
│   ├── login.html          # Login page
│   ├── register.html       # Registration page
│   ├── doctors.html        # Doctor directory
│   ├── about.html          # About page
│   ├── admin/              # Admin templates
│   │   ├── dashboard.html
│   │   ├── users.html
│   │   ├── doctors.html
│   │   ├── appointments.html
│   │   └── ...
│   ├── doctor/             # Doctor templates
│   │   ├── dashboard.html
│   │   ├── appointments.html
│   │   ├── prescriptions.html
│   │   └── ...
│   ├── patient/            # Patient templates
│   │   ├── dashboard.html
│   │   ├── appointments.html
│   │   ├── book-appointment.html
│   │   └── ...
│   └── errors/             # Error pages
│       ├── 404.html
│       ├── 403.html
│       └── 500.html
│
├── static/                  # Static assets
│   ├── css/
│   │   └── style.css       # Custom styling
│   ├── js/
│   │   └── script.js       # JavaScript functions
│   └── images/             # Image assets
│
└── Documentation/
    ├── SETUP_GUIDE.md      # Detailed setup instructions
    ├── QUICK_START.md      # 5-minute quick start
    ├── FEATURES.md         # Complete feature list
    └── PROJECT_INDEX.md    # Project reference guide
```

---

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.8+
- MongoDB Atlas account (free at https://www.mongodb.com/cloud/atlas)
- Internet connection

### Installation

#### 1️⃣ Set Up MongoDB Atlas
1. Go to https://www.mongodb.com/cloud/atlas
2. Create an account and cluster (M0 free tier)
3. Get your connection string and replace `password` with your actual password
4. Change database name to `hospital_db`

**Example connection string:**
```
mongodb+srv://yourUsername:yourPassword@cluster0.mongodb.net/hospital_db?retryWrites=true&w=majority
```

#### 2️⃣ Configure Environment Variables
Create/update `.env` file in the project root:
```env
MONGO_URI=mongodb+srv://yourUsername:yourPassword@cluster0.mongodb.net/hospital_db?retryWrites=true&w=majority
SECRET_KEY=your_secret_key_here
```

#### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4️⃣ Load Sample Data
```bash
python seed_data.py
```

#### 5️⃣ Run the Application
**Windows:**
```bash
python app.py
```
Or double-click `run.bat`

**Mac/Linux:**
```bash
python3 app.py
```

#### 6️⃣ Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

---

## 🔑 Demo Credentials

| Role | Email | Password |
|------|-------|----------|
| Admin | admin@hospital.com | admin123 |
| Doctor | sarah.johnson@hospital.com | doctor123 |
| Patient | alice@example.com | patient123 |

---

## 🌐 Application Routes

### Public Routes
| Route | Description |
|-------|-------------|
| `/` | Home page |
| `/about` | About hospital |
| `/doctors` | Doctor directory |
| `/login` | User login |
| `/register` | Patient registration |

### Admin Routes
| Route | Description |
|-------|-------------|
| `/admin` | Admin dashboard |
| `/admin/users` | User management |
| `/admin/doctors` | Doctor management |
| `/admin/add-doctor` | Add new doctor |
| `/admin/patients` | Patient management |
| `/admin/appointments` | Appointment tracking |

### Doctor Routes
| Route | Description |
|-------|-------------|
| `/doctor` | Doctor dashboard |
| `/doctor/appointments` | View appointments |
| `/doctor/prescriptions` | Manage prescriptions |
| `/doctor/add-prescription` | Create prescription |
| `/doctor/profile` | Edit profile |

### Patient Routes
| Route | Description |
|-------|-------------|
| `/patient` | Patient dashboard |
| `/patient/appointments` | View appointments |
| `/patient/book-appointment` | Book new appointment |
| `/patient/prescriptions` | View prescriptions |
| `/patient/profile` | Edit profile |

---

## 📦 Dependencies

All required Python packages are listed in `requirements.txt`:

```
Flask==2.3.3              # Web framework
Flask-Login==0.6.2        # User session management
Flask-WTF==1.1.1          # Form protection
WTForms==3.0.1            # Form handling
pymongo==4.5.0            # MongoDB driver
python-dotenv==1.0.0      # Environment variables
werkzeug==2.3.7           # Password hashing & utilities
Pillow>=9.0.0             # Image processing
email-validator==2.0.0    # Email validation
```

---

## 🎯 Core Files Explained

| File | Purpose |
|------|---------|
| `app.py` | Main Flask application with all routes and logic |
| `database.py` | MongoDB connection and initialization |
| `models.py` | User and data model definitions |
| `config.py` | Application configuration settings |
| `seed_data.py` | Creates demo users and data for testing |
| `requirements.txt` | Python package dependencies |

---

## 🔒 Security Features

- ✅ Password hashing with Werkzeug
- ✅ CSRF protection on all forms
- ✅ Session-based authentication
- ✅ Role-based access control
- ✅ Secure cookie handling
- ✅ Input validation on forms

---

## 📊 Database Collections

The MongoDB database includes the following collections:

- **users** - User accounts (admin, doctors, patients)
- **appointments** - Scheduled appointments
- **prescriptions** - Digital prescriptions
- **doctors** - Doctor profiles and information
- **patients** - Patient medical records

---

## 🐛 Troubleshooting

### MongoDB Connection Error
- Verify your MongoDB URI in `.env`
- Check MongoDB Atlas IP whitelist (allow all: `0.0.0.0/0`)
- Ensure MongoDB cluster is running

### Port 5000 Already in Use
```bash
# On Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On Mac/Linux
lsof -i :5000
kill -9 <PID>
```

### Import Errors
```bash
pip install --upgrade -r requirements.txt
```

---

## 📖 Additional Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup instructions
- **[QUICK_START.md](QUICK_START.md)** - 5-minute quick start
- **[FEATURES.md](FEATURES.md)** - Complete feature list
- **[PROJECT_INDEX.md](PROJECT_INDEX.md)** - Project reference

---

## 🤝 Contributing

For improvements or bug reports, please follow these steps:
1. Create a new branch for your feature
2. Make your changes
3. Test thoroughly
4. Submit a pull request with detailed description

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 📞 Support

For support or questions:
- Check the documentation files
- Review the demo credentials and test accounts
- Verify MongoDB Atlas connection settings
- Check browser console for JavaScript errors

---

## 🎉 Ready to Get Started?

1. Follow the **Quick Start Guide** above
2. Login with demo credentials
3. Explore the admin, doctor, and patient dashboards
4. Create your own accounts and customize the system

**Happy coding!** 🚀
