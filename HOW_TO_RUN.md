# 🚀 How to Run EnerGyaan - Complete Guide

This comprehensive guide will walk you through running the EnerGyaan Energy Prediction & Analytics Platform on your local machine or server environment.

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Prerequisites](#prerequisites)
3. [Project Structure](#project-structure)
4. [Installation](#installation)
5. [Configuration](#configuration)
6. [Running the Application](#running-the-application)
7. [Testing the API](#testing-the-api)
8. [Stopping the Application](#stopping-the-application)
9. [Running Tests](#running-tests)
10. [Production Deployment](#production-deployment)
11. [Troubleshooting](#troubleshooting)
12. [API Quick Reference](#api-quick-reference)

---

## 📊 Project Overview

**EnerGyaan** is a full-stack energy prediction and analytics platform that includes:

- **Backend API**: Flask-based REST API for energy predictions
- **Frontend UI**: React-based web interface for user interaction
- **Machine Learning Models**: LSTM and XGBoost models for energy consumption forecasting
- **Database**: SQLite for user and prediction data storage
- **Authentication**: JWT-based user authentication and authorization
- **Security**: Rate limiting, input validation, and error handling

**Core Technologies**:
- **Backend**: Python, Flask, SQLAlchemy, TensorFlow, XGBoost
- **Frontend**: React, Tailwind CSS, Recharts* **UI Experience**: Modern dashboard with responsive cards, prediction charts, and history filtering- **Database**: SQLite
- **Testing**: pytest with 35+ unit tests

---

## ✅ Prerequisites

Before you begin, ensure you have the following installed:

### Required Software

1. **Python 3.8 or higher**
   - Check: `python --version`
   - Download from: https://www.python.org/downloads/

2. **Node.js and npm (for frontend)**
   - Check: `node --version` and `npm --version`
   - Download from: https://nodejs.org/

3. **Git (optional, for version control)**
   - Check: `git --version`
   - Download from: https://git-scm.com/

### System Requirements

- **RAM**: Minimum 4GB (8GB recommended)
- **Disk Space**: At least 2GB for dependencies
- **OS**: Windows, macOS, or Linux

### Recommended Tools

- **Postman** or **curl** for API testing: https://www.postman.com/downloads/
- **VS Code**: https://code.visualstudio.com/
- **Python virtual environment**: Built into Python 3.3+

---

## 🗂️ Project Structure

```
EnerGyaan/
│
├── server/                              # Backend (Flask API)
│   ├── main.py                         # Application entry point
│   ├── requirements.txt                # Python dependencies
│   ├── pytest.ini                      # Test configuration
│   ├── app/
│   │   ├── __init__.py
│   │   ├── config.py                   # Configuration management
│   │   ├── models/                     # ML models (LSTM, XGBoost)
│   │   ├── routes/                     # API endpoints / routes
│   │   ├── services/                   # Business logic layer
│   │   ├── database/                   # Database setup & migrations
│   │   └── utils/                      # Helper functions
│   ├── tests/                          # Unit and integration tests
│   └── instance/                       # Instance-specific files (SQLite DB)
│
├── client/                              # Frontend (React)
│   ├── package.json                    # Node.js dependencies
│   ├── public/
│   │   └── index.html                  # HTML entry point
│   ├── src/
│   │   ├── App.js                      # Main React component
│   │   ├── index.js                    # React root
│   │   ├── components/                 # Reusable UI components
│   │   ├── pages/                      # Page components
│   │   ├── services/                   # API integration
│   │   └── styles/                     # CSS styling
│   └── tailwind.config.js              # Tailwind CSS configuration
│
├── docs/                               # Documentation
│   ├── api-spec.md                     # API specifications
│   └── architecture.md                 # System architecture
│
├── HOW_TO_RUN.md                       # This file
├── QUICK_START_GUIDE.md                # Quick start instructions
└── README.md                           # Project overview
```

---

## 🔧 Installation

Follow these steps to install and set up the project.

### Step 1: Clone/Download the Project

```bash
# If using git:
git clone <repository-url>
cd EnerGyaan

# Or navigate to the project directory if already downloaded
cd c:\Users\gawal\Desktop\Projects\EnerGyaan
```

### Step 2: Set Up the Backend

#### 2.1 Navigate to the server directory

```bash
cd server
```

#### 2.2 Create a Python Virtual Environment

A virtual environment isolates project dependencies from your system Python.

**On Windows (PowerShell):**
```bash
python -m venv ..\.venv
..\.venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```bash
python -m venv ..\venv
..\venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
python3 -m venv ../venv
source ../venv/bin/activate
```

You should see `(venv)` or `(.venv)` appear in your terminal.

#### 2.3 Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs all required packages including:
- Flask and Flask extensions
- SQLAlchemy (ORM)
- TensorFlow (LSTM model)
- XGBoost (regression model)
- pytest (testing framework)
- And many others...

Expected output example:
```
Successfully installed Flask-2.3.0 SQLAlchemy-2.0.0 TensorFlow-2.13.0 ...
```

### Step 3: Set Up the Frontend

#### 3.1 Navigate to the client directory

From the project root:
```bash
cd client
```

#### 3.2 Install Node.js Dependencies

```bash
npm install
```

This installs packages including:
- React
- React Router
- Recharts (charting library)
- Tailwind CSS
- And other dependencies

Expected output:
```
added XXX packages, and audited XXX packages in XXs
```

---

## ⚙️ Configuration

### Backend Configuration (.env file)

Create a `.env` file in the `server/` directory with the following settings:

```bash
# server/.env

# Flask Configuration
FLASK_ENV=development
DEBUG=False

# JWT Secret Key (Change this in production!)
JWT_SECRET_KEY=your-super-secret-key-change-in-production-12345

# Database Configuration
DATABASE_URI=sqlite:///energyaam.db

# JWT Token Expiration (in seconds, default: 3600 = 1 hour)
JWT_TOKEN_EXPIRES=3600

# Logging Level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
LOG_LEVEL=INFO

# Security Settings
SESSION_COOKIE_SECURE=False
SESSION_COOKIE_HTTPONLY=True

# Rate Limiting (optional, for Redis in production)
# REDIS_URL=redis://localhost:6379
```

**Important Notes:**
- Keep `JWT_SECRET_KEY` secret and change it for production
- `FLASK_ENV=development` enables auto-reload on code changes
- Set `DEBUG=False` in production
- The SQLite database file will be created automatically in `server/instance/`

### Frontend Configuration

The frontend is configured to connect to the backend API at `http://localhost:5000`.

If running on a different host/port, update the API base URL in [client/src/services/api.js](client/src/services/api.js).

---

## ▶️ Running the Application

### Option 1: Run Backend and Frontend Separately (Recommended for Development)

#### Terminal 1: Run the Backend (Flask API)

```bash
# From project root
cd server

# Activate virtual environment (if not already active)
# Windows: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source ../.venv/bin/activate

# Run the Flask application
python main.py
```

**Expected output:**
```
 * Running on http://0.0.0.0:5000/
 * Press CTRL+C to quit
 * Restarting with reloader
 * Debugger is active!
```

The API will be available at `http://localhost:5000`

#### Terminal 2: Run the Frontend (React)

```bash
# From project root (new terminal)
cd client

# Start the development server
npm start
```

**Expected output:**
```
On Your Network: http://xxx.xxx.xxx.xxx:3000
Local:           http://localhost:3000
```

The frontend will automatically open at `http://localhost:3000` in your browser.

### Option 2: Build Frontend for Production

If you want to build an optimized production version:

```bash
cd client
npm run build
```

This creates a `build/` directory with optimized files.

---

## 🧪 Testing the API

### 1. Health Check Endpoint

Test if the API is running:

**Using curl:**
```bash
curl http://localhost:5000/api/health
```

**Expected response:**
```json
{
  "status": "success",
  "message": "API is running",
  "data": {
    "status": "healthy",
    "version": "v1"
  }
}
```

### 2. User Registration

**Using curl:**
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "SecurePassword123!"
  }'
```

**Using Postman:**
1. Method: POST
2. URL: `http://localhost:5000/api/auth/register`
3. Body (JSON):
   ```json
   {
     "username": "testuser",
     "email": "test@example.com",
     "password": "SecurePassword123!"
   }
   ```

**Expected response:**
```json
{
  "status": "success",
  "message": "User registered successfully",
  "data": {
    "user_id": 1,
    "username": "testuser",
    "email": "test@example.com"
  }
}
```

### 3. User Login

**Using curl:**
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "SecurePassword123!"
  }'
```

**Expected response:**
```json
{
  "status": "success",
  "message": "Login successful",
  "data": {
    "access_token": "eyJhbGciOiJIUzI1NiIs...",
    "user_id": 1,
    "username": "testuser"
  }
}
```

Save the `access_token` for the next requests.

### 4. Make a Prediction

The application supports two prediction endpoints.

#### XGBoost Prediction
```bash
curl -X POST http://localhost:5000/api/predict/xgb \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "energy_usage_kWh": 12.5,
    "temperature": 27.0,
    "humidity": 55.0,
    "tariff": 0.16
  }'
```

#### LSTM Prediction
```bash
curl -X POST http://localhost:5000/api/predict/lstm \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "sequence": [
      {"energy": 11.2, "temperature": 26.3, "humidity": 53.1, "tariff": 0.15},
      {"energy": 10.8, "temperature": 25.7, "humidity": 54.2, "tariff": 0.15}
      // include 24 hourly records in the real request
    ]
  }'
```

**Expected response:**
```json
{
  "status": "success",
  "message": "Prediction successful",
  "data": {
    "predicted_energy": 85.42,
    "model_used": "xgb",
    "timestamp": "2024-01-15T10:30:00Z"
  }
}
```

### 5. Get Prediction History

**Using curl:**
```bash
curl -X GET http://localhost:5000/api/history \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

**Optional query parameters:**
- `model=xgb`
- `model=lstm`
- `limit=50`
- `offset=0`

**Expected response:**
```json
{
  "status": "success",
  "message": "History retrieved successfully",
  "data": {
    "predictions": [
      {
        "model": "xgb",
        "prediction": 12.34,
        "timestamp": "2024-04-14T12:00:00",
        "input": {
          "energy_usage_kWh": 11.5,
          "temperature": 26.1,
          "humidity": 52.0,
          "tariff": 0.15
        }
      }
    ],
    "total": 1,
    "limit": 100,
    "offset": 0
  }
}
```

---

## 🛑 Stopping the Application

### Stop the Backend Server
Press `CTRL+C` in the terminal running the Flask server.

### Stop the Frontend Server
Press `CTRL+C` in the terminal running the React development server.

### Deactivate Virtual Environment (Optional)
```bash
deactivate
```

---

## 🧬 Running Tests

The project includes comprehensive unit tests using pytest.

### Run All Tests

```bash
# Navigate to server directory
cd server

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=app tests/
```

### Run Specific Test File

```bash
pytest tests/test_auth.py -v
pytest tests/test_prediction.py -v
```

### Expected Output

```
======================== test session starts ========================
collected 35 items

tests/test_auth.py::test_register_success PASSED              [ 2%]
tests/test_auth.py::test_register_duplicate_email PASSED      [ 5%]
tests/test_prediction.py::test_predict_valid_input PASSED     [10%]
...
========================= 35 passed in 2.34s =========================
```

---

## 🌐 Production Deployment

### Important: Security Checklist

Before deploying to production:

- [ ] Set `DEBUG=False` in `.env`
- [ ] Change `JWT_SECRET_KEY` to a strong random string
- [ ] Set `SESSION_COOKIE_SECURE=True` (requires HTTPS)
- [ ] Use a production WSGI server (Gunicorn, uWSGI)
- [ ] Set up HTTPS/SSL certificates
- [ ] Use a production database (PostgreSQL, MySQL)
- [ ] Configure proper logging
- [ ] Set up environment-specific configuration
- [ ] Enable rate limiting with Redis
- [ ] Set up monitoring and alerting

### Using Gunicorn (Recommended)

```bash
# Install Gunicorn
pip install gunicorn

# Run the application
cd server
gunicorn -w 4 -b 0.0.0.0:5000 main:app
```

### Production Environment File

```bash
# server/.env.production
FLASK_ENV=production
DEBUG=False
JWT_SECRET_KEY=<use-a-strong-random-key>
DATABASE_URI=postgresql://user:password@localhost/energyaan_db
SESSION_COOKIE_SECURE=True
LOG_LEVEL=WARNING
REDIS_URL=redis://localhost:6379
```

---

## 🆘 Troubleshooting

### Issue 1: Python Not Found
**Problem**: `python: command not found` or `'python' is not recognized`

**Solution**:
- Ensure Python is installed: `python --version`
- Windows: Add Python to PATH or use `python.exe`
- Use `python3` instead of `python` on macOS/Linux

### Issue 2: Port 5000 Already in Use
**Problem**: `Address already in use` or `EADDRINUSE: address already in use :::5000`

**Solution**:
```bash
# Find process using port 5000
# Windows:
netstat -ano | findstr :5000

# macOS/Linux:
lsof -i :5000

# Kill the process (replace PID with actual process ID)
# Windows:
taskkill /PID <PID> /F

# macOS/Linux:
kill -9 <PID>

# Or use a different port:
# In main.py, change:
# app.run(debug=True, port=5001)
```

### Issue 3: Virtual Environment Not Activating
**Problem**: `(venv)` or `(.venv)` doesn't appear in terminal

**Solution**:
- Windows PowerShell: Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Use Command Prompt instead of PowerShell
- Check the virtual environment path is correct

### Issue 4: Dependencies Installation Fails
**Problem**: Errors during `pip install -r requirements.txt`

**Solution**:
```bash
# Upgrade pip first
pip install --upgrade pip

# Try installing with compatibility mode
pip install -r requirements.txt --use-deprecated=legacy-resolver

# Check for specific package issues
pip install Flask-SQLAlchemy SQLAlchemy
```

### Issue 5: Database Lock Error
**Problem**: `database is locked` when running the app

**Solution**:
```bash
# Delete the old database
rm server/instance/energyaam.db

# The app will recreate it automatically
python main.py
```

### Issue 6: React Frontend Won't Load
**Problem**: `npm start` fails or page is blank

**Solution**:
```bash
# Clear npm cache
npm cache clean --force

# Delete node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Make sure backend is running on port 5000
cd client
npm start
```

### Issue 7: CORS Errors
**Problem**: Frontend can't communicate with backend (CORS error)

**Solution**:
- Ensure backend is running: `http://localhost:5000`
- Check [client/src/services/api.js](client/src/services/api.js) has correct API URL
- Backend should have CORS enabled (it does by default)
- Try in different browser or incognito mode

### Issue 8: Models Not Loading
**Problem**: `Model file not found` errors

**Solution**:
- Check model files exist in `server/app/models/lstm/` and `server/app/models/xgboost/`
- Ensure paths in `app/models/model_loader.py` are correct
- Try removing and reinstalling TensorFlow: `pip install --upgrade tensorflow`

---

## 📚 API Quick Reference

### Base URL
```
http://localhost:5000/api
```

### Authentication Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Login and get JWT token |

### Prediction Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---|
| POST | `/predict/xgb` | Predict energy usage with the XGBoost model | ✅ Yes |
| POST | `/predict/lstm` | Predict the next hour with the LSTM model | ✅ Yes |
| GET | `/history` | Get user's prediction history | ✅ Yes |

### Health & Info Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check endpoint |

### Request Headers

All authenticated requests require:
```
Authorization: Bearer <your_access_token>
Content-Type: application/json
```

### Prediction Parameters

#### XGBoost Request Body
```json
{
  "energy_usage_kWh": 12.5,
  "temperature": 26.3,
  "humidity": 55.4,
  "tariff": 0.16
}
```

#### LSTM Request Body
```json
{
  "sequence": [
    {"energy": 11.2, "temperature": 26.3, "humidity": 53.1, "tariff": 0.15},
    {"energy": 10.8, "temperature": 25.9, "humidity": 54.0, "tariff": 0.15}
    // include 24 hourly records in the real request
  ]
}
```

---

## 📖 Additional Resources

- [API Specification](docs/api-spec.md)
- [System Architecture](docs/architecture.md)
- [Quick Start Guide](QUICK_START_GUIDE.md)
- [README](README.md)
- Flask Documentation: https://flask.palletsprojects.com/
- React Documentation: https://react.dev/
- SQLAlchemy Documentation: https://docs.sqlalchemy.org/

---

## ❓ Frequently Asked Questions

**Q: Can I use a different database?**
A: Yes! Update `DATABASE_URI` in `.env` to use PostgreSQL, MySQL, etc. Change `SQLALCHEMY_DATABASE_URI` in `server/app/config.py`.

**Q: How do I change the server port?**
A: Edit `server/main.py` and change `app.run(port=5000)` to your desired port.

**Q: How do I see detailed logs?**
A: Set `LOG_LEVEL=DEBUG` in `.env` file.

**Q: Is the app production-ready?**
A: Yes! Follow the "Production Deployment" section carefully and ensure all security checks are completed.

**Q: How do I update dependencies?**
A: Run `pip list --outdated` to see outdated packages, then `pip install --upgrade <package_name>`.

---

## 📞 Support

For issues, bugs, or questions:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review existing issues in repository
3. Check logs: `tail -f server/logs/app.log`
4. Contact development team or create an issue

---

**Last Updated**: April 14, 2024  
**Version**: 1.0.0

