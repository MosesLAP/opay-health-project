# MediCheck - AI-Powered Rural Health Symptom Analyzer

<div align="center">

🏥 **Healthcare Innovation for Rural Nigeria** 🌍

![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

[Live Demo](#live-demo) • [Quick Start](#quick-start) • [Features](#features) • [Deployment](#deployment)

</div>

---

## 🎯 Overview

**MediCheck** is an AI-powered health symptom assessment tool designed for rural and underserved communities in Northern Nigeria, particularly Bauchi and Jigawa states. The application provides intelligent medical triage recommendations while maintaining complete offline functionality.

### Problem Statement
Rural Nigeria faces critical healthcare challenges:
- 🏥 Limited access to qualified doctors and clinics
- 🛣️ Long distances to nearest health facility (50+ km)
- ⏰ Treatment delays due to inaccessibility
- 📊 High maternal mortality rates (512 per 100,000 births)
- 💾 No integrated health records system

### Our Solution
MediCheck provides:
- ✅ **First-line symptom screening** using AI
- ✅ **Intelligent triage** (Urgent/Consult/Self-Care)
- ✅ **Works completely offline** with local SQLite database
- ✅ **Zero deployment cost** (free Streamlit Cloud)
- ✅ **Privacy-first design** (no cloud data transmission)
- ✅ **Community-focused** interface for health workers

---

## ✨ Key Features

### 🔍 Intelligent Symptom Analysis
```
Input: Age, Sex, Symptoms
  ↓
AI Analysis Engine (Google AI + Rule-based)
  ↓
Output: Triage Category + Follow-up Questions + Recommendations
```

**Triage Categories:**
- 🚨 **URGENT** - Seek immediate emergency care
- 🟡 **CONSULT DOCTOR** - Professional evaluation needed
- 🟢 **SELF-CARE** - Home management with monitoring

### 💾 Offline-First Architecture
- **Local SQLite Database**: All assessments stored locally
- **No Cloud Dependency**: Works without internet
- **Portable Deployment**: USB, Android, Docker options
- **HIPAA-Ready**: Patient data never leaves device

### 🎨 Professional Medical UI
- **Clean Dashboard**: Medical-grade interface design
- **Sidebar Navigation**: Quick access to all features
- **Responsive Design**: Works on tablets and phones
- **Color-Coded Results**: Visual triage indicators

### 📊 Assessment Management
- **Assessment History**: Track all patient interactions
- **Statistical Dashboard**: Insights on usage patterns
- **Exportable Data**: For health system integration

### 🌐 Multi-Language Ready
Framework prepared for:
- Hausa (Northern Nigeria)
- Yoruba (Southwest)
- Igbo (Southeast)
- English (Default)

---

## 🚀 Quick Start (5 minutes)

### Prerequisites
- Python 3.9+ ([Download](https://www.python.org/downloads/))
- 300 MB free disk space

### Installation

**1. Clone or Download**
```bash
git clone https://github.com/YOUR_USERNAME/medicheck-app.git
cd medicheck-app
```

**2. Create Virtual Environment**
```bash
# Windows
python -m venv venv && venv\Scripts\activate

# Mac/Linux
python3 -m venv venv && source venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

**4. Run Locally**
```bash
streamlit run app.py
```

**5. Open Browser**
```
http://localhost:8501
```

✅ **App is now running!**

### First Assessment
1. Select symptoms from the sidebar
2. Enter patient age and sex
3. Click "🔍 Analyze Symptoms"
4. Review triage category and recommendations

---

## 🌍 Deployment

### Option 1: Streamlit Cloud (Recommended - FREE)

**Easiest deployment with auto-updates:**

1. Push code to GitHub (public repository)
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Click "New app" → Select your GitHub repo
4. Your app is live in 2-5 minutes!

**Unique URL**: `https://medicheck-yourname.streamlit.app`

**See detailed guide**: [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)

### Option 2: Docker (Self-Hosted)

```bash
docker build -t medicheck .
docker run -p 8501:8501 medicheck
```

### Option 3: USB Portable (Offline)

Install on USB drive for clinic use:
```bash
# See DEPLOYMENT_GUIDE.md for full instructions
```

### Option 4: Android Tablet (Field Workers)

Deploy via Termux on Android:
```bash
apt install python
pip install -r requirements.txt
streamlit run app.py
```

---

## 🤖 AI Configuration

### Rule-Based Engine (Default - Always Works)
- Uses clinical symptom classification
- Works 100% offline
- Proven pattern matching
- No API costs

### Google Generative AI (Optional - Enhanced)
- Deeper symptom analysis
- Better follow-up questions
- Graceful fallback to rules
- Free tier: 60 requests/minute

**Setup (2 minutes):**
1. Get free API key: [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
2. Add to `.streamlit/secrets.toml`:
```
GOOGLE_API_KEY = "your-key-here"
```
3. Restart app

---

## 📋 Technical Stack

| Component | Technology | Version |
|-----------|-----------|---------|
| **Framework** | Streamlit | 1.28.1 |
| **Language** | Python | 3.9+ |
| **Database** | SQLite 3 | Built-in |
| **AI (Optional)** | Google Generative AI | 0.3.0 |
| **Data Processing** | Pandas | 2.0.3 |
| **Frontend** | HTML/CSS | Native |

### Architecture
```
┌─────────────────────────────────────┐
│         Streamlit Web UI            │
│  (Dashboard, Forms, Analytics)      │
└────────────┬────────────────────────┘
             │
    ┌────────┴────────┐
    │                 │
┌───▼──────────┐  ┌───▼──────────────┐
│  AI Engine   │  │  SQLite DB       │
│ (Google AI + │  │ (Assessments)    │
│  Rule-Based) │  │ (Offline)        │
└──────────────┘  └──────────────────┘
```

---

## 📊 Database Schema

### assessments Table
```sql
CREATE TABLE assessments (
    id INTEGER PRIMARY KEY,
    date TEXT,                    -- ISO format timestamp
    age INTEGER,
    sex TEXT,                     -- Male/Female/Other
    symptoms TEXT,                -- JSON array
    triage_category TEXT,         -- Urgent/Consult/Self-Care
    diagnosis TEXT,               -- AI assessment
    follow_up_questions TEXT      -- JSON array
)
```

### Data Privacy
✅ All data stored locally
✅ No cloud transmission
✅ No tracking/analytics
✅ User has full control

---

## 🎓 Use Cases

### 1️⃣ Community Health Worker
```
Device: Android tablet in clinic
Usage: Screen 50+ patients daily
Benefit: Faster triage, priority cases
Data: Used to build health insights
```

### 2️⃣ Rural Clinic
```
Device: Laptop in health center
Usage: First-line assessment
Benefit: Reduce unnecessary referrals
Cost: Free (no subscription)
```

### 3️⃣ Health System Integration
```
Device: Multiple locations
Usage: Build aggregate health data
Benefit: Policy decisions for rural health
Data: Export to health systems
```

### 4️⃣ Emergency Medical Team
```
Device: Offline USB installation
Usage: Field assessments
Benefit: Triage without connectivity
Data: Sync when internet available
```

---

## 📈 Impact Metrics

**Target Impact (Year 1):**
- 🏥 Reach 50+ health facilities
- 👥 Screen 10,000+ patients
- ⏱️ Reduce clinic wait time by 40%
- 💰 Save ₦500,000+ in unnecessary referrals
- 🚑 Identify 500+ urgent cases early

**Scaling Goals:**
- Multi-language support (3 local languages)
- Integration with existing health systems
- Mobile-first application
- SMS/USSD interface for feature phones

---

## 🔒 Security & Privacy

| Aspect | Implementation |
|--------|-----------------|
| **Data Storage** | Encrypted SQLite on device |
| **Data Transmission** | Optional (user controlled) |
| **User Authentication** | None required (privacy-first) |
| **Compliance** | HIPAA-ready architecture |
| **Updates** | Automatic via GitHub |

### Privacy Promise
✅ We don't collect personal data
✅ We don't track users
✅ We don't sell or share data
✅ All data is yours to control

---

## 🛠️ Troubleshooting

### Common Issues

**1. "ModuleNotFoundError: No module named 'streamlit'"**
```bash
pip install streamlit
```

**2. Port 8501 already in use**
```bash
streamlit run app.py --server.port 8502
```

**3. Google AI not responding**
- Check API key is valid
- Verify quota not exceeded
- App will fallback to rule-based engine

**4. Database issues**
- Delete `medicheck.db` file
- App will recreate it automatically

**More solutions**: See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md#troubleshooting)

---

## 📚 Documentation

| Document | Purpose |
|----------|---------|
| **README.md** | This file - Project overview |
| **DEPLOYMENT_GUIDE.md** | Step-by-step setup & deployment |
| **ARCHITECTURE.md** | Technical design details |
| **CODE_COMMENTS** | Inline documentation in app.py |

---

## 🚀 Development Roadmap

### Phase 1: MVP ✅ (Current)
- [x] Symptom checker
- [x] Offline database
- [x] Professional UI
- [x] Single language (English)

### Phase 2: Enhanced (Q1 2025)
- [ ] Multi-language support
- [ ] Mobile app
- [ ] Health worker dashboard
- [ ] SMS integration

### Phase 3: Integration (Q2 2025)
- [ ] Health system APIs
- [ ] Patient records
- [ ] Telemedicine referral
- [ ] Analytics platform

### Phase 4: Scale (Q3 2025)
- [ ] 10+ health systems
- [ ] 50,000+ patients
- [ ] Feature phone support
- [ ] Offline sync

---

## 🤝 Contributing

We welcome contributions! Areas we need help with:

- 🌐 **Translations**: Hausa, Yoruba, Igbo
- 📱 **Mobile App**: Flutter/React Native developer
- 🔧 **Backend**: Health system integration
- 🎨 **Design**: UI/UX improvement
- 📊 **Data**: Clinical validation of symptoms

Fork the repo, make changes, and submit a pull request!

---

## 📄 License

MIT License - Free for educational and commercial use

**Attribution**: Built for OPay Innovation Challenge

---

## 👥 Team

**MediCheck Development Team**
- Lead Developer: [ALHAJI MUSA ADAMU]
- Healthcare Advisor: [MOHAMMED HASSAN MODIBBO]
- UX Designer: [SOLOMON MOSES]

---

## 📞 Support

### Getting Help
- 📖 Read the [Deployment Guide](DEPLOYMENT_GUIDE.md)
- 🤔 Check [Troubleshooting](DEPLOYMENT_GUIDE.md#troubleshooting)
- 💬 Open an issue on GitHub
- 📧 Email: MOSESSOLOMON555@GMAIL.COM

### External Resources
- [Streamlit Docs](https://docs.streamlit.io)
- [Python Docs](https://docs.python.org)
- [Google AI Docs](https://ai.google.dev)

---

## 🏆 Recognition

**MediCheck** is a submission to the **OPay Innovation Challenge** focusing on:

✅ Healthcare accessibility in rural Nigeria
✅ AI-powered health decision support
✅ Offline-first architecture for connectivity gaps
✅ Scalable, sustainable solution
✅ Zero-cost deployment model

**Challenge Goals Addressed:**
- Innovation in healthcare ✓
- Financial inclusion ✓
- Social impact ✓
- Technical excellence ✓
- Scalability ✓

---

<div align="center">

## 🌍 Making Healthcare Accessible in Rural Nigeria

### "Every person deserves access to basic health screening, regardless of location"

[🚀 Try Live Demo](#live-demo) • [📖 Read Docs](DEPLOYMENT_GUIDE.md) • [⭐ Star us on GitHub](https://github.com)

---

**Built with ❤️ for rural communities**

*Last updated: June 2026*
*Version: 1.0.0*

</div>
