# MediCheck - HealthTech AI Symptom Checker
## Complete Setup & Deployment Guide

**OPay Innovation Challenge - Rural Healthcare Innovation Prototype**

---

## 📋 Table of Contents
1. [Local Setup & Running](#local-setup--running)
2. [Streamlit Cloud Deployment](#streamlit-cloud-deployment)
3. [Google AI Configuration](#google-ai-configuration)
4. [Offline Deployment Options](#offline-deployment-options)
5. [Troubleshooting](#troubleshooting)
6. [Project Structure](#project-structure)

---

## 🚀 Local Setup & Running

### Prerequisites
- **Python 3.9 or higher** installed on your computer
- **pip** (comes with Python)
- **Git** (optional, for version control)
- **Text editor** (VS Code, Notepad++, etc.)

### Step 1: Install Python
If you don't have Python installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **Mac**: Use Homebrew: `brew install python3`
- **Linux**: `sudo apt-get install python3 python3-pip`

Verify installation:
```bash
python --version
pip --version
```

### Step 2: Create Project Folder
```bash
# Create a new folder for the project
mkdir medicheck-app
cd medicheck-app
```

### Step 3: Create Virtual Environment (Recommended)
A virtual environment keeps your project dependencies isolated.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, you should see `(venv)` at the start of your terminal line.

### Step 4: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- **Streamlit**: Web app framework
- **Pandas**: Data handling
- **Google Generative AI**: (Optional) AI analysis

### Step 5: Run the Application Locally
```bash
streamlit run app.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Your browser should automatically open. If not, click the URL.

### Step 6: Test the Application
1. Select symptoms from the left sidebar
2. Enter age and sex
3. Click "🔍 Analyze Symptoms"
4. View the assessment results
5. Explore other tabs (History, About, Settings)

### To Stop the Application
Press `Ctrl+C` in your terminal.

---

## ☁️ Streamlit Cloud Deployment

### Why Streamlit Cloud?
✅ **Free tier** available
✅ **No server management**
✅ **Automatic HTTPS**
✅ **Easy sharing** with unique URL
✅ **Real-time updates** from GitHub

### Step 1: Prepare Your Code on GitHub

**Option A: Using Git (Recommended)**

1. Install Git if not already installed: [git-scm.com](https://git-scm.com/)

2. Initialize Git repository in your project folder:
```bash
git init
git add app.py requirements.txt
git commit -m "Initial commit: MediCheck HealthTech App"
```

3. Create GitHub account (if you don't have one): [github.com](https://github.com)

4. Create a new repository:
   - Go to [github.com/new](https://github.com/new)
   - Repository name: `medicheck-app`
   - Description: "AI-powered rural health symptom checker"
   - Make it **Public**
   - Click "Create repository"

5. Push your code to GitHub:
```bash
git remote add origin https://github.com/YOUR_USERNAME/medicheck-app.git
git branch -M main
git push -u origin main
```

**Option B: Manual Upload**

1. Go to your GitHub repository
2. Click "Add file" → "Upload files"
3. Select `app.py` and `requirements.txt`
4. Click "Commit changes"

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)

2. Click "New app"

3. Connect GitHub account:
   - Click "GitHub" button
   - Authorize Streamlit access to your repositories
   - Select your GitHub account

4. Select repository and file:
   - **Repository**: `YOUR_USERNAME/medicheck-app`
   - **Branch**: `main`
   - **Main file path**: `app.py`

5. Click "Deploy!"

**Deployment takes 2-5 minutes.** You'll see:
```
Installing dependencies...
Running app.py...
App is live at: https://medicheck-app-XXXXX.streamlit.app
```

### Step 3: Access Your App
- Your unique URL: `https://medicheck-app-YOURNAME.streamlit.app`
- Share this URL with anyone
- No login required by default

### Step 4: Updates & Maintenance
Any changes you push to GitHub are **automatically deployed**:
```bash
# Make changes to app.py
git add app.py
git commit -m "Add new feature"
git push origin main
```

Watch deployment progress on Streamlit Cloud dashboard.

---

## 🤖 Google AI Configuration

### Why Add Google AI?
- **Enhanced Analysis**: Deeper symptom understanding
- **Graceful Fallback**: Works offline with rule-based engine
- **Free Tier**: 60 requests per minute for free

### Step 1: Get Google API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)

2. Click "Get API Key" button

3. Click "Create API Key in new Google Cloud project"

4. Copy your API Key (looks like: `AIza...`)

⚠️ **Never share this key publicly!**

### Step 2: Add Key to Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)

2. Click on your deployed app

3. Click the **three dots** (⋯) → "Settings"

4. Click "Secrets" section

5. Add your secret:
```
GOOGLE_API_KEY = "your-api-key-here"
```

6. Click "Save"

App restarts automatically.

### Step 3: Local Testing with API Key

For local development, create `.streamlit/secrets.toml`:

**Windows:**
```
mkdir .streamlit
notepad .streamlit\secrets.toml
```

**Mac/Linux:**
```bash
mkdir -p .streamlit
nano .streamlit/secrets.toml
```

Add this content:
```
GOOGLE_API_KEY = "your-api-key-here"
```

Save and restart your app:
```bash
streamlit run app.py
```

### Step 4: Verify It Works

In Settings tab, check:
- "Google AI Status: ✅ Configured"
- Symptom analysis now uses AI model

---

## 🌐 Offline Deployment Options

The app is designed to work **completely offline** without Google AI or internet. Perfect for rural Nigeria!

### Option 1: USB Portable Installation

**Perfect for**: Health clinics, community centers, portable use

```bash
# Step 1: Create portable folder structure
medicheck-portable/
├── app.py
├── requirements.txt
├── .streamlit/
│   └── config.toml
├── venv/           # Virtual environment
└── medicheck.db    # SQLite database

# Step 2: On USB drive, create: medicheck-portable folder

# Step 3: Copy app.py and requirements.txt to USB

# Step 4: On target computer, open Command Prompt/Terminal in USB folder:
python -m venv venv
venv\Scripts\activate  # (Windows)
source venv/bin/activate  # (Mac/Linux)
pip install -r requirements.txt

# Step 5: Run from USB:
streamlit run app.py
```

### Option 2: Docker Container (Offline)

For IT administrators deploying across multiple sites:

**Create Dockerfile:**
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY app.py .
COPY .streamlit/ .streamlit/

EXPOSE 8501

CMD ["streamlit", "run", "app.py"]
```

**Build and run:**
```bash
docker build -t medicheck-app .
docker run -p 8501:8501 medicheck-app
```

### Option 3: Android Tablet (Via Termux)

Deploy on Android tablets for field health workers:

1. Install Termux from Google Play
2. Install Python: `apt install python`
3. Follow local setup steps
4. Keep app running: `streamlit run app.py`

### Option 4: Standalone Executable (PyInstaller)

Convert to Windows .exe (single file):

```bash
pip install pyinstaller
pyinstaller --onefile --add-data "medicheck.db:." app.py
```

Executable created in `dist/app.exe`

---

## 🛠️ Troubleshooting

### Issue 1: "Command 'streamlit' not found"

**Solution:**
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate      # Windows

# Reinstall streamlit
pip install streamlit
```

### Issue 2: "ModuleNotFoundError: No module named 'google'"

**Solution:**
```bash
pip install google-generativeai
```

### Issue 3: Port 8501 already in use

**Solution:**
```bash
# Use different port
streamlit run app.py --server.port 8502
```

Or kill the existing process:
```bash
# Mac/Linux
lsof -ti:8501 | xargs kill -9

# Windows
netstat -ano | findstr :8501
taskkill /PID YOUR_PID /F
```

### Issue 4: App won't start on Streamlit Cloud

**Check:**
1. `requirements.txt` has correct format
2. No typos in `app.py`
3. GitHub repository is public
4. Branch is `main` (not `master`)

**Redeploy:**
- Delete app from Streamlit Cloud dashboard
- Wait 5 minutes
- Deploy again

### Issue 5: Google API not working

**Verify:**
1. API key is valid (not expired)
2. Google generative AI quota not exceeded
3. Check Settings tab: "Google AI Status"
4. If offline, rule-based engine activates automatically

---

## 📁 Project Structure

```
medicheck-app/
│
├── app.py                          # Main application (570+ lines)
├── requirements.txt                # Python dependencies
├── README.md                       # Project documentation
├── DEPLOYMENT_GUIDE.md            # This file
│
├── .streamlit/
│   ├── config.toml               # Streamlit configuration
│   └── secrets.toml              # API keys (don't commit!)
│
├── .gitignore                     # Files to ignore in Git
│   └── .streamlit/secrets.toml
│   └── venv/
│   └── *.db
│
├── venv/                          # Virtual environment (local only)
│   ├── Scripts/                  # Windows
│   └── bin/                      # Mac/Linux
│
└── medicheck.db                   # SQLite database (auto-created)
    └── assessments              # Table: patient assessments
    └── symptoms_database        # Table: symptom reference
```

---

## 📊 Features Breakdown

### ✅ Implemented Features

| Feature | Status | Description |
|---------|--------|-------------|
| Symptom Input Form | ✅ | Age, sex, symptom selection |
| AI Triage Engine | ✅ | Urgent/Consult/Self-Care categorization |
| Follow-up Questions | ✅ | Context-aware clinical questions |
| Offline Support | ✅ | Rule-based analysis works offline |
| SQLite Database | ✅ | Local persistent storage |
| Professional UI | ✅ | Medical dashboard design |
| Google AI Integration | ✅ | Optional enhanced analysis |
| Assessment History | ✅ | Track past assessments |
| About/Impact Section | ✅ | Social impact narrative |
| Settings Panel | ✅ | Configuration & database management |

### 🚀 Future Enhancements

- [ ] Multi-language support (Hausa, Yoruba, Igbo)
- [ ] Integration with health systems
- [ ] Mobile app (Flutter/React Native)
- [ ] Telemedicine referral system
- [ ] Advanced analytics dashboard
- [ ] Medication interaction checker
- [ ] Lab integration APIs
- [ ] SMS/USSD interface for feature phones

---

## 📞 Support & Documentation

### External Resources
- **Streamlit Docs**: [docs.streamlit.io](https://docs.streamlit.io)
- **Python Docs**: [python.org/docs](https://docs.python.org)
- **Google AI API**: [ai.google.dev](https://ai.google.dev)
- **SQLite Docs**: [sqlite.org](https://sqlite.org)

### Common Commands

```bash
# Create virtual environment
python -m venv venv

# Activate environment
source venv/bin/activate          # Mac/Linux
venv\Scripts\activate              # Windows

# Install dependencies
pip install -r requirements.txt

# Run app locally
streamlit run app.py

# Run on different port
streamlit run app.py --server.port 8502

# Clear cache
streamlit cache clear

# Update dependencies
pip install --upgrade streamlit

# Deactivate environment
deactivate
```

---

## 🏆 OPay Innovation Challenge Context

**Hackathon Brief:**
- **Theme**: Healthcare Innovation + Financial Inclusion
- **Target**: Rural underserved communities in Northern Nigeria
- **Timeline**: 3-day development sprint
- **Focus Areas**: 
  - AI/ML for healthcare
  - Offline-first architecture
  - Community impact
  - Scalability

**MediCheck Addresses:**
✅ Healthcare inequality
✅ Limited doctor access
✅ AI-powered decision support
✅ Offline capability for connectivity gaps
✅ Zero-cost deployment

---

## 📝 Deployment Checklist

Before submitting to OPay:

- [ ] App runs locally without errors
- [ ] All features work (Symptom Checker, History, About)
- [ ] Code is clean and commented
- [ ] requirements.txt has all dependencies
- [ ] App deployed to Streamlit Cloud
- [ ] Sharing link works publicly
- [ ] Google API key configured (optional)
- [ ] Database persists assessments
- [ ] Offline mode works
- [ ] README documentation complete

---

## 🎯 Next Steps

1. **Day 1**: Local development & testing (✅ Complete)
2. **Day 2**: Deploy to Streamlit Cloud
3. **Day 3**: 
   - Add Google AI configuration
   - Create demo presentation
   - Prepare social impact narrative
   - Test on mobile browsers

---

## 📄 License & Attribution

**MediCheck** - Open source healthcare innovation
Built for the OPay Innovation Challenge

Created with:
- Python 3.9+
- Streamlit framework
- Google Generative AI
- SQLite database

---

**Happy Deploying! 🚀**

For questions or issues, consult the troubleshooting section or the official Streamlit documentation.
