# 🚀 Quick Start Guide

## 30 Seconds to Running

### Step 1: Get MongoDB URI (5 minutes)
1. Go to https://www.mongodb.com/cloud/atlas
2. Create account → Create cluster → Copy connection string
3. Replace `password` and change database to `hospital_db`

### Step 2: Update .env
Open `.env` file and update MONGO_URI with your connection string

### Step 3: Load Sample Data
```bash
c:\python314\python.exe seed_data.py
```

### Step 4: Run Application
```bash
c:\python314\python.exe app.py
```

### Step 5: Open Browser
```
http://localhost:5000
```

### Step 6: Login
- Email: admin@hospital.com
- Password: admin123

---

## 📦 What's Included

✅ Complete Flask application  
✅ MongoDB integration  
✅ 20+ HTML templates  
✅ Custom CSS styling  
✅ JavaScript functions  
✅ Admin dashboard  
✅ Doctor dashboard  
✅ Patient dashboard  
✅ Appointment system  
✅ Prescription management  
✅ All packages installed  
✅ Demo data ready  
✅ Error pages  
✅ Responsive design  

---

## 🎯 Main URLs

| URL | Purpose |
|-----|---------|
| http://localhost:5000 | Home page |
| http://localhost:5000/login | Login |
| http://localhost:5000/register | Sign up |
| http://localhost:5000/doctors | Doctor list |
| http://localhost:5000/admin | Admin dashboard |
| http://localhost:5000/doctor | Doctor dashboard |
| http://localhost:5000/patient | Patient dashboard |

---

## 🔑 Demo Accounts

```
Admin:    admin@hospital.com / admin123
Doctor:   sarah.johnson@hospital.com / doctor123
Patient:  alice@example.com / patient123
```

---

## 📂 Key Files

```
app.py              → Main application
database.py         → MongoDB setup
models.py           → User model
seed_data.py        → Sample data loader
.env                → Configuration
templates/          → HTML files
static/             → CSS & JavaScript
```

---

## 🛠️ Commands

### Load Database
```bash
c:\python314\python.exe seed_data.py
```

### Run Application
```bash
c:\python314\python.exe app.py
```

### Install Packages
```bash
pip install -r requirements.txt
```

### Stop Application
Press `CTRL + C` in terminal

---

## ⚠️ Common Issues

**"MongoDB connection failed"**
- Update MONGO_URI in .env with your credentials

**"Port 5000 already in use"**
- Kill process: `netstat -ano | findstr :5000` then `taskkill /PID <id> /F`

**"Module not found"**
- Run: `pip install -r requirements.txt`

---

## 📚 Documentation Files

- `README.md` - Full documentation
- `SETUP_GUIDE.md` - Detailed setup instructions
- `FEATURES.md` - Complete feature list
- `QUICK_START.md` - This file

---

## ✨ That's It!

Your Hospital Management System is ready to use. Enjoy! 🎉

For detailed info, see README.md or SETUP_GUIDE.md
