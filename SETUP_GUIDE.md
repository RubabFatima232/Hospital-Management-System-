# 🏥 Hospital Management System - Setup Guide

Welcome! This guide will help you get the Hospital Management System running on your computer.

## ✅ Completed Tasks

Your project has been fully built with all these components:

- ✅ Flask backend with authentication
- ✅ MongoDB Atlas integration ready
- ✅ Responsive HTML/CSS templates
- ✅ Admin, Doctor, and Patient dashboards  
- ✅ Appointment scheduling system
- ✅ Prescription management
- ✅ All required Python packages installed
- ✅ Database models configured
- ✅ Error handling implemented

## 🚀 Quick Start (5 Minutes)

### Step 1: Set Up MongoDB Atlas

MongoDB is where your data will be stored. It's free and cloud-based.

1. **Create MongoDB Account**
   - Go to: https://www.mongodb.com/cloud/atlas
   - Click "Sign Up"
   - Create your account (free)

2. **Create a Database**
   - Click "Build a Cluster"
   - Select M0 (Free Tier)
   - Choose your preferred region (closest to you)
   - Click "Create Cluster" (wait 3-5 minutes)

3. **Get Your Connection String**
   - Go to your cluster page
   - Click "Connect"
   - Select "Connect your application"
   - Choose "Python" and version "3.6 or later"
   - Copy the connection string
   - **Important**: Replace the password with your actual password and change the database name to `hospital_db`

   Example:
   ```
   mongodb+srv://yourUsername:yourPassword@cluster0.mongodb.net/hospital_db?retryWrites=true&w=majority
   ```

### Step 2: Configure Your Application

1. **Open the `.env` file** in the project folder
   
2. **Replace the MONGO_URI** with your connection string:
   ```
   MONGO_URI=mongodb+srv://yourUsername:yourPassword@cluster0.mongodb.net/hospital_db?retryWrites=true&w=majority
   ```

3. Save the file

### Step 3: Load Sample Data

Run the seed script to populate the database with demo data:

```bash
c:\python314\python.exe seed_data.py
```

You should see:
```
🌱 Seeding Hospital Management System database...
✅ Admin created: admin@hospital.com / admin123
✅ Doctor: sarah.johnson@hospital.com / doctor123
...
🎉 Database seeded successfully!
```

### Step 4: Start the Application

**On Windows:**
- Double-click `run.bat` OR
- Run: `c:\python314\python.exe app.py`

**On Mac/Linux:**
```bash
python3 app.py
```

You'll see:
```
 * Running on http://localhost:5000
 * Debug mode: on
```

### Step 5: Access the Application

Open your browser and go to: **http://localhost:5000**

## 📋 Demo Credentials

Once the application is running, use these login credentials:

### Admin Account
- **Email**: admin@hospital.com
- **Password**: admin123
- **Access**: Full system administration, user management, all reports

### Doctor Account  
- **Email**: sarah.johnson@hospital.com
- **Password**: doctor123
- **Access**: Appointment management, prescriptions, patient consultations

### Patient Account
- **Email**: alice@example.com
- **Password**: patient123
- **Access**: Book appointments, view prescriptions, manage health records

## 🎯 What You Can Do

### As Admin
- 📊 View system statistics
- 👥 Manage users (activate/deactivate)
- 🏥 Manage doctors and their profiles
- 📅 Manage all appointments
- 👨‍⚕️ Manage patients

### As Doctor
- 📅 View your appointments
- ✍️ Add treatment notes
- 💊 Create prescriptions for patients
- 👤 Update your profile

### As Patient
- 📅 Book appointments with available doctors
- 💊 View your prescriptions
- 👤 Update your health information
- 📋 View appointment history

## 📂 Project Structure

```
Hospital Management System/
│
├── app.py                    # Main Flask application
├── database.py              # MongoDB connection
├── models.py                # User authentication model
├── requirements.txt         # Python packages
├── .env                     # Configuration file
├── README.md                # Full documentation
│
├── templates/               # HTML pages
│   ├── base.html           # Navigation & layout
│   ├── index.html          # Home page
│   ├── login.html          # Login page
│   ├── register.html       # Sign up page
│   ├── admin/              # Admin pages
│   ├── doctor/             # Doctor pages
│   └── patient/            # Patient pages
│
└── static/                 # CSS & JavaScript
    ├── css/style.css       # Styling
    └── js/script.js        # Frontend functions
```

## 🔧 Important Files to Know

| File | Purpose |
|------|---------|
| `.env` | Your secret configuration (MongoDB URI, API keys) |
| `app.py` | The main Flask application with all routes |
| `database.py` | MongoDB connection setup |
| `seed_data.py` | Loads demo data into database |
| `requirements.txt` | List of Python packages |

## 📦 What Gets Installed

When you run `pip install -r requirements.txt`, you get:

- **Flask 2.3.3** - Web framework
- **Flask-Login 0.6.2** - User authentication
- **PyMongo 4.5.0** - MongoDB driver
- **Werkzeug 2.3.7** - Security (password hashing)
- **python-dotenv 1.0.0** - Environment variables
- And other supporting libraries

All already installed! ✅

## 🆘 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'flask'"

**Solution**: Install packages again
```bash
pip install -r requirements.txt
```

### Problem: "MongoDB connection failed"

**Solution**:
1. Check your `.env` file has the correct MONGO_URI
2. Verify MongoDB Atlas cluster is created
3. Check your MongoDB credentials are correct
4. Ensure network access is allowed in MongoDB Atlas security settings

### Problem: "Port 5000 already in use"

**Solution**: Kill the process using port 5000:
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

### Problem: "Address already in use"

**Solution**: Use a different port:
```bash
python app.py --port 5001
```

## 🌐 Accessing From Another Computer

To access from another computer on your network:

1. Find your computer's IP address:
   ```bash
   # Windows
   ipconfig
   
   # Mac/Linux
   ifconfig
   ```

2. Replace `localhost` with your IP:
   ```
   http://192.168.1.100:5000
   ```

## 📱 Making It Production-Ready

To deploy to production (Render, Heroku, etc.):

1. **Update `.env` for production:**
   ```env
   DEBUG=False
   FLASK_ENV=production
   SECRET_KEY=<generate-a-complex-random-key>
   ```

2. **Push to GitHub** and connect to hosting platform

3. **Set environment variables** on hosting platform

4. **Database**: MongoDB Atlas already cloud-hosted ☁️

## 💡 Pro Tips

1. **Create custom doctors**: Go to Admin → Add Doctor
2. **Backup your data**: Use MongoDB Atlas backup features
3. **Check logs**: Look at the terminal when running `app.py`
4. **Test email**: The system doesn't send emails by default (development mode)
5. **Speed**: The application runs faster with Debug=False in production

## 🎓 Learning More

- Flask Documentation: https://flask.palletsprojects.com/
- MongoDB Atlas: https://www.mongodb.com/cloud/atlas
- Bootstrap 5: https://getbootstrap.com/
- Python: https://python.org/

## 📞 Support Resources

- GitHub Issues: Report bugs
- MongoDB Support: https://support.mongodb.com/
- Flask Community: https://flask.palletsprojects.com/community/

---

## ✨ Next Steps

1. ✅ Set up MongoDB Atlas
2. ✅ Update `.env` file  
3. ✅ Load seed data: `python seed_data.py`
4. ✅ Start app: `python app.py`
5. ✅ Visit: http://localhost:5000
6. ✅ Login with demo credentials
7. ✅ Explore the system!

**You're all set! Happy coding! 🚀**

---

**Version**: 1.0.0 | **Last Updated**: 2024
