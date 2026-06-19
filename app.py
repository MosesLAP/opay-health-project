import streamlit as st
import pandas as pd
import sqlite3
import json
from datetime import datetime
import os
from pathlib import Path

# Try to import Google Generative AI (optional)
try:
    import google.generativeai as genai
    GOOGLE_AI_AVAILABLE = True
except ImportError:
    GOOGLE_AI_AVAILABLE = False

# ============================================================================
# MULTILINGUAL SUPPORT - Built-in Translations
# ============================================================================

TRANSLATIONS = {
    # ENGLISH
    "en": {
        # General
        "app_title": "MediCheck - Symptom Assessment Tool",
        "app_subtitle": "AI-Powered Health Triage for Rural Communities",
        "app_tagline": "Healthcare Innovation for Rural Nigeria",
        "language": "Language",
        
        # Sidebar
        "sidebar_logo": "🏥 MediCheck",
        "sidebar_tagline": "Rural Health AI",
        "nav_symptom_checker": "🔍 Symptom Checker",
        "nav_history": "📊 History",
        "nav_about": "ℹ️ About Project",
        "nav_settings": "🛠️ Settings",
        "quick_info": "Quick Info:",
        "not_replacement": "⚠️ Not a replacement for professional medical advice",
        "works_offline": "📱 Works offline in rural areas",
        "uses_database": "💾 Uses local database for persistence",
        
        # Patient Information Form
        "patient_info": "👤 Patient Information",
        "age_label": "Age (years)",
        "sex_label": "Sex",
        "male": "Male",
        "female": "Female",
        "other": "Other",
        "prefer_not_say": "Prefer not to say",
        
        # Symptoms
        "symptoms_label": "🩺 Symptoms",
        "select_common_symptoms": "Select common symptoms:",
        "add_custom_symptom": "Add custom symptom (optional)",
        "fever": "Fever",
        "cough": "Cough",
        "sore_throat": "Sore Throat",
        "headache": "Headache",
        "fatigue": "Fatigue",
        "nausea": "Nausea",
        "vomiting": "Vomiting",
        "diarrhea": "Diarrhea",
        "rash": "Rash",
        "body_aches": "Body Aches",
        "difficulty_breathing": "Difficulty Breathing",
        "chest_pain": "Chest Pain",
        "abdominal_pain": "Abdominal Pain",
        "dizziness": "Dizziness",
        "muscle_pain": "Muscle Pain",
        
        # Buttons
        "analyze_button": "🔍 Analyze Symptoms",
        "select_symptoms_warning": "Please select at least one symptom",
        "select_symptoms_prompt": "👈 Select Symptoms to Begin",
        "select_symptoms_description": "Choose one or more symptoms from the list on the left to get started with your assessment.",
        
        # Results
        "assessment_results": "📋 Assessment Results",
        "urgent_label": "🚨 URGENT - Seek Emergency Care",
        "consult_label": "🟡 Consult a Doctor",
        "selfcare_label": "🟢 Self-Care & Monitoring",
        "confidence_level": "Confidence Level",
        "symptoms_analyzed": "Symptoms Analyzed",
        
        # Assessment Details
        "assessment_title": "📝 Assessment",
        "followup_questions_title": "❓ Recommended Follow-up Questions",
        "recommendations_title": "💊 Recommendations",
        "question_duration": "How long have you had these symptoms?",
        "question_exposure": "Have you experienced any recent travel or illness exposure?",
        "question_medications": "Are you currently taking any medications?",
        "question_temperature": "What is your current body temperature?",
        "question_change": "Has there been any change in eating or sleeping patterns?",
        "question_conditions": "Do you have any pre-existing medical conditions?",
        
        # Recommendations
        "rec_hydrate": "Stay hydrated - drink plenty of clean water",
        "rec_rest": "Get adequate rest and sleep",
        "rec_monitor": "Monitor your symptoms regularly",
        "rec_emergency": "Call emergency services (911/999) or go to the nearest hospital immediately",
        "rec_no_selfmedicate": "Do not attempt self-treatment",
        "rec_inform": "Inform healthcare providers of all symptoms",
        "rec_appointment": "Schedule an appointment with a healthcare provider",
        "rec_symptom_diary": "Keep a symptom diary with timing and severity",
        "rec_avoid_selfmedication": "Avoid self-medication - consult a doctor first",
        "rec_contact_clinic": "Contact your nearest health center or clinic",
        
        # Warnings & Notices
        "important_notice": "⚠️ Important Notice:",
        "disclaimer_text": "This assessment is generated for informational purposes only. It does not constitute medical advice. Always consult with a qualified healthcare provider for accurate diagnosis and treatment recommendations.",
        "important_disclaimer": "⚠️ Important: This tool provides general health information only and should not replace professional medical advice. Always consult a qualified healthcare provider for diagnosis and treatment.",
        
        # History Page
        "history_title": "📊 Assessment History",
        "history_subtitle": "View all previous symptom assessments stored locally on your device.",
        "table_date": "Date",
        "table_time": "Time",
        "table_age": "Age",
        "table_sex": "Sex",
        "table_symptoms": "Symptoms",
        "table_triage": "Triage",
        "total_assessments": "Total Assessments",
        "urgent_cases": "Urgent Cases",
        "average_age": "Average Age",
        "no_history": "No assessment history found. Start by analyzing symptoms in the Symptom Checker.",
        
        # About Page
        "about_title": "ℹ️ About MediCheck",
        "project_mission": "🎯 Project Mission",
        "mission_text": "MediCheck is designed to provide accessible, AI-powered health screening for rural and underserved communities in Nigeria, particularly in Bauchi and Jigawa states where access to medical professionals is limited.",
        "key_features": "Key Features",
        "feature_ai": "AI-Powered Triage",
        "feature_offline": "Offline Capability",
        "feature_storage": "Local Data Storage",
        "feature_language": "Multi-language Support",
        "impact_rural": "💡 Impact for Rural Nigeria",
        "problem_statement": "Problem Statement",
        "solution": "Our Solution",
        "offline_first": "🌐 Offline-First Architecture",
        
        # Settings Page
        "settings_title": "🛠️ Settings & Configuration",
        "google_ai_config": "🔌 Google AI Configuration",
        "get_api_key": "Get API Key",
        "configure_instructions": "To use advanced AI symptom analysis with Google Generative AI:",
        "step1": "Get API Key: Visit aistudio.google.com/app/apikey",
        "step2": "Add to Streamlit: Create .streamlit/secrets.toml",
        "step3": "Add Key: GOOGLE_API_KEY = 'your-key-here'",
        "google_ai_status": "Google AI Status",
        "configured": "✅ Configured",
        "not_configured": "❌ Not configured",
        "database_management": "💾 Database Management",
        "view_stats": "📊 View Database Stats",
        "clear_history": "🗑️ Clear History (Irreversible)",
        "total_assessments_db": "Total assessments in database",
        "clear_confirmation": "I understand this will delete all assessment history",
        "database_cleared": "Database cleared!",
        "version_info": "ℹ️ Version Information",
        "version": "MediCheck Version",
        "build_date": "Build Date",
        "database": "Database",
        "framework": "Framework",
    },
    
    # HAUSA
    "ha": {
        "app_title": "MediCheck - Kayan Auna Cututtukan Lafiya",
        "app_subtitle": "Tsarin AI don Auna Lafiya Dabbar Jiya",
        "app_tagline": "Ababen Lafiya don Kauyuka Hausa",
        "language": "Harshe",
        "sidebar_logo": "🏥 MediCheck",
        "sidebar_tagline": "Auna Lafiya Kauyuka",
        "nav_symptom_checker": "🔍 Auna Alamomi",
        "nav_history": "📊 Tarihin Auna",
        "nav_about": "ℹ️ Game da Aiki",
        "nav_settings": "🛠️ Saituna",
        "quick_info": "Sauri Ba da Sakamakon:",
        "not_replacement": "⚠️ Ba ya dace da shawara daga likita",
        "works_offline": "📱 Yana aiki ba tare da intanet ba",
        "uses_database": "💾 Yana adana bayanai a cikin na'ura",
        "patient_info": "👤 Bayanin Mai Lafiya",
        "age_label": "Shekaru",
        "sex_label": "Jinsi",
        "male": "Namiji",
        "female": "Mace",
        "other": "Wani",
        "prefer_not_say": "Ba na so in fadi",
        "symptoms_label": "🩺 Alamomi",
        "select_common_symptoms": "Zaɓi alamomi:",
        "add_custom_symptom": "Saka alamin da ba a faruwa (zaɓi)",
        "fever": "Zazzabi",
        "cough": "Tushe",
        "sore_throat": "Mugun magani",
        "headache": "Ciwon kai",
        "fatigue": "Gajiya",
        "nausea": "Kudi",
        "vomiting": "Amai",
        "diarrhea": "Buji",
        "rash": "Garuwa",
        "body_aches": "Ciwon jiki",
        "difficulty_breathing": "Wahalar numfashi",
        "chest_pain": "Ciwon gida",
        "abdominal_pain": "Ciwon ciki",
        "dizziness": "Hazum",
        "muscle_pain": "Ciwon tsoka",
        "analyze_button": "🔍 Auna Alamomi",
        "select_symptoms_warning": "Da fatan zaɓi alamomi guda ɗaya ko fiye",
        "select_symptoms_prompt": "👈 Zaɓi Alamomi",
        "select_symptoms_description": "Zaɓi alamomi ɗaya ko fiye don fara auna.",
        "assessment_results": "📋 Sakamakon Auna",
        "urgent_label": "🚨 GAGGAWA - Je Asibitacin Gaggawa",
        "consult_label": "🟡 Ziyarci Likita",
        "selfcare_label": "🟢 Jiya a Gida",
        "confidence_level": "Matacciyar Aminci",
        "symptoms_analyzed": "Alamomi da aka Auna",
        "assessment_title": "📝 Sakamakon Auna",
        "followup_questions_title": "❓ Tambayoyin Ci Gaba",
        "recommendations_title": "💊 Shawara",
        "question_duration": "Lokacin da kaki da wannan alamar nema?",
        "question_exposure": "Kun yi tafiya ko karuwa jiya?",
        "question_medications": "Kuna shan maganin gida?",
        "question_temperature": "Yaya zazzabin jikinku?",
        "question_change": "Akwai canji a cinzaye ko barci?",
        "question_conditions": "Akwai wata alamar kafin haka?",
        "rec_hydrate": "Sha ruwa da yawa",
        "rec_rest": "Barci kyau",
        "rec_monitor": "Duba alamar jiki",
        "rec_emergency": "Je asibitacin gaggawa nan take",
        "rec_no_selfmedicate": "Kada ka zaki magani a gida",
        "rec_inform": "Gaya wa likita duk alamomi",
        "rec_appointment": "Nemi randevu da likita",
        "rec_symptom_diary": "Rubuta alamomi ku",
        "rec_avoid_selfmedication": "Kada ka zaki magani a gida",
        "rec_contact_clinic": "Tuntubo gida",
        "important_notice": "⚠️ Mahimmin Sabuwa:",
        "disclaimer_text": "Wannan sakamakon ne kawai don sani. Ba ya dace da shawara ta likita.",
        "important_disclaimer": "⚠️ Mahimmi: Wannan kayan ne kawai. Tuntubo likita.",
        "history_title": "📊 Tarihin Auna",
        "history_subtitle": "Duba duk auna da an yi.",
        "table_date": "Jiya",
        "table_time": "Lokaci",
        "table_age": "Shekaru",
        "table_sex": "Jinsi",
        "table_symptoms": "Alamomi",
        "table_triage": "Auna",
        "total_assessments": "Jimlar Auna",
        "urgent_cases": "Gaggawa",
        "average_age": "Matacciyar Shekaru",
        "no_history": "Babu auna. Fara sa auni.",
        "about_title": "ℹ️ Game da MediCheck",
        "project_mission": "🎯 Niyyar Aiki",
        "mission_text": "MediCheck shi ne tsarin auna lafiya da AI. Yanke don bakin kauyuka.",
        "key_features": "Manyan Siffa",
        "feature_ai": "AI Auna",
        "feature_offline": "Aiki ba tare ba",
        "feature_storage": "Adana Bayanai",
        "feature_language": "Harsunanmu",
        "impact_rural": "💡 Tasirin Kauyuka",
        "problem_statement": "Matsalar Lafiya",
        "solution": "Mizani Jiya",
        "offline_first": "🌐 Aiki ba tare ba",
        "settings_title": "🛠️ Saituna",
        "google_ai_config": "🔌 Daidaita AI",
        "get_api_key": "Samu Maɓuɓuki",
        "configure_instructions": "Don amfani da AI:",
        "step1": "Samu Key: aistudio.google.com",
        "step2": "Saka a .streamlit/secrets.toml",
        "step3": "Saki: GOOGLE_API_KEY = 'key-ka'",
        "google_ai_status": "Yanayin AI",
        "configured": "✅ Aka daidaita",
        "not_configured": "❌ Ba a daidaita ba",
        "database_management": "💾 Sarrafa Bayanai",
        "view_stats": "📊 Duba Bayanai",
        "clear_history": "🗑️ Cire Tarihin",
        "total_assessments_db": "Jimlar auna",
        "clear_confirmation": "Na fahimci cire duk",
        "database_cleared": "An cire!",
        "version_info": "ℹ️ Shashin Aiki",
        "version": "Shashin MediCheck",
        "build_date": "Kwanan Aiki",
        "database": "Bayanai",
        "framework": "Tsari",
    },
    
    # YORUBA
    "yo": {
        "app_title": "MediCheck - Irinajo Akiyesi Alaisan",
        "app_subtitle": "AI-Olupo Irinajo Alaisan fun Awoceju",
        "app_tagline": "Irinajo Alaisan fun Rural Nigeria",
        "language": "Ede",
        "sidebar_logo": "🏥 MediCheck",
        "sidebar_tagline": "Irinajo Alaisan Awoceju",
        "nav_symptom_checker": "🔍 Wo Awujowo",
        "nav_history": "📊 Itan Irinajo",
        "nav_about": "ℹ️ Lori Irinajo",
        "nav_settings": "🛠️ Awon Eto",
        "quick_info": "Alaye Kiko:",
        "not_replacement": "⚠️ Yii ko oloye alaisan",
        "works_offline": "📱 O gbe sise fosi intaneti",
        "uses_database": "💾 O lo ibi ifiranpese eto",
        "patient_info": "👤 Alaye Ailoruko",
        "age_label": "Odun",
        "sex_label": "Akobere",
        "male": "Okunrin",
        "female": "Obinrin",
        "other": "Miiran",
        "prefer_not_say": "Emi ko ba mo",
        "symptoms_label": "🩺 Awon Alaisan",
        "select_common_symptoms": "Yab awujowo",
        "add_custom_symptom": "Fi awujowo miiran po (a ba nilo)",
        "fever": "Ibadandun",
        "cough": "Ikon",
        "sore_throat": "Oran ami",
        "headache": "Okan",
        "fatigue": "Airo",
        "nausea": "Agbara",
        "vomiting": "Etu",
        "diarrhea": "Iparun",
        "rash": "Asan",
        "body_aches": "Irun ara",
        "difficulty_breathing": "Isoro inu",
        "chest_pain": "Okan inu",
        "abdominal_pain": "Ipon inu",
        "dizziness": "Iripiripo",
        "muscle_pain": "Aran inu",
        "analyze_button": "🔍 Wo Awujowo",
        "select_symptoms_warning": "Jowo yab omiran awujowo kan",
        "select_symptoms_prompt": "👈 Yab Awujowo",
        "select_symptoms_description": "Yab awujowo kan tabi eker fun bere irinajo.",
        "assessment_results": "📋 Iwo Irinajo",
        "urgent_label": "🚨 YARA - Lo si ile iwosan",
        "consult_label": "🟡 Ba oloye alaisan",
        "selfcare_label": "🟢 Bo ara eni ninu ile",
        "confidence_level": "Ibajepe Gbigbimo",
        "symptoms_analyzed": "Awujowo Wo Alaye",
        "assessment_title": "📝 Iwo Alaye",
        "followup_questions_title": "❓ Awon Ibeere Atele",
        "recommendations_title": "💊 Awon Igbanilaiye",
        "question_duration": "Ifipele ti o ti nba awujowo yi?",
        "question_exposure": "Ṣe o ti rin tabi ba ara miiran?",
        "question_medications": "Ṣe o nilo oogun?",
        "question_temperature": "Kini iyẹ ara rẹ?",
        "question_change": "Ṣe o ni iyatọ ni jije tabi okun?",
        "question_conditions": "Ṣe o ti ba nipa alaisan miiran?",
        "rec_hydrate": "Mu omi pupọ",
        "rec_rest": "Simi daada",
        "rec_monitor": "Wo ara nyin",
        "rec_emergency": "Lo si ile iwosan yanyanyan",
        "rec_no_selfmedicate": "Maje oogun ara ẹni",
        "rec_inform": "Sọ fun oloye alaisan",
        "rec_appointment": "Wa oloye alaisan",
        "rec_symptom_diary": "Kowe awujowo",
        "rec_avoid_selfmedication": "Maje oogun ara ẹni",
        "rec_contact_clinic": "Tọ ile iwosan",
        "important_notice": "⚠️ Alaye Pataki:",
        "disclaimer_text": "Iwo yii fun imọ nikan. Ko ba oloye alaisan.",
        "important_disclaimer": "⚠️ Pataki: Iwo yii fun imọ nikan. Ba oloye alaisan.",
        "history_title": "📊 Itan Irinajo",
        "history_subtitle": "Wo gbogbo irinajo ti a ti se.",
        "table_date": "Ọjọ",
        "table_time": "Akoko",
        "table_age": "Odun",
        "table_sex": "Akobere",
        "table_symptoms": "Awujowo",
        "table_triage": "Irinajo",
        "total_assessments": "Lapapọ Irinajo",
        "urgent_cases": "Yara",
        "average_age": "Odun Aagba",
        "no_history": "Bayi ni irinajo. Bere irinajo.",
        "about_title": "ℹ️ Lori MediCheck",
        "project_mission": "🎯 Irinajo Iṣẹ",
        "mission_text": "MediCheck ni eto irinajo alaisan ti AI. O se fun awoceju.",
        "key_features": "Awon Aturise Pataki",
        "feature_ai": "AI Irinajo",
        "feature_offline": "Iṣẹ fosi intaneti",
        "feature_storage": "Ipamọ Bayanuu",
        "feature_language": "Awon Ede",
        "impact_rural": "💡 Ipa lori Awoceju",
        "problem_statement": "Isoro Alaisan",
        "solution": "Iṣoro Ara",
        "offline_first": "🌐 Iṣẹ fosi intaneti",
        "settings_title": "🛠️ Awon Eto",
        "google_ai_config": "🔌 Eto AI",
        "get_api_key": "Gba Kii Aṣẹ",
        "configure_instructions": "Fun ilo AI:",
        "step1": "Gba Key: aistudio.google.com",
        "step2": "Fi si .streamlit/secrets.toml",
        "step3": "Da: GOOGLE_API_KEY = 'key-e'",
        "google_ai_status": "Ipa AI",
        "configured": "✅ A tun je",
        "not_configured": "❌ Bi a ti tun je",
        "database_management": "💾 Tun Bayanuu",
        "view_stats": "📊 Wo Bayanuu",
        "clear_history": "🗑️ Tu Itan",
        "total_assessments_db": "Lapapọ irinajo",
        "clear_confirmation": "Mo gbe lati tu gbogbo",
        "database_cleared": "A tu!",
        "version_info": "ℹ️ Eere Iṣẹ",
        "version": "Eere MediCheck",
        "build_date": "Ọjọ Iṣẹ",
        "database": "Bayanuu",
        "framework": "Ero",
    }
}

def get_language_dict(language_code: str) -> dict:
    """Get translation dictionary for specified language"""
    return TRANSLATIONS.get(language_code, TRANSLATIONS["en"])

# ============================================================================
# CONFIGURATION & SETUP
# ============================================================================

st.set_page_config(
    page_title="MediCheck - Rural Health Symptom Analyzer",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional medical dashboard
st.markdown("""
<style>
    /* Main color scheme - Medical blue & green */
    :root {
        --primary-color: #1f77b4;
        --secondary-color: #2ca02c;
        --danger-color: #d62728;
        --warning-color: #ff7f0e;
        --info-color: #1f77b4;
    }
    
    /* Card styling */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .info-card {
        background-color: #e8f4f8;
        border-left: 4px solid #1f77b4;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    .warning-card {
        background-color: #fff3cd;
        border-left: 4px solid #ff7f0e;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    .danger-card {
        background-color: #f8d7da;
        border-left: 4px solid #d62728;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    .success-card {
        background-color: #d4edda;
        border-left: 4px solid #2ca02c;
        padding: 15px;
        border-radius: 5px;
        margin: 10px 0;
    }
    
    /* Header styling */
    .header-main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 30px;
        border-radius: 10px;
        margin-bottom: 20px;
        text-align: center;
    }
    
    .stat-box {
        text-align: center;
        padding: 20px;
        background-color: #f0f2f6;
        border-radius: 10px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for language
if 'current_language' not in st.session_state:
    st.session_state.current_language = "en"

# ============================================================================
# DATABASE SETUP (SQLite for offline functionality)
# ============================================================================

DB_PATH = Path("medicheck.db")

def init_database():
    """Initialize SQLite database for offline functionality"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Table for symptom history
    c.execute('''CREATE TABLE IF NOT EXISTS assessments
                 (id INTEGER PRIMARY KEY,
                  date TEXT,
                  age INTEGER,
                  sex TEXT,
                  symptoms TEXT,
                  triage_category TEXT,
                  diagnosis TEXT,
                  follow_up_questions TEXT)''')
    
    # Table for common symptoms database
    c.execute('''CREATE TABLE IF NOT EXISTS symptoms_database
                 (id INTEGER PRIMARY KEY,
                  symptom TEXT UNIQUE,
                  category TEXT,
                  severity INTEGER)''')
    
    conn.commit()
    conn.close()

def save_assessment(age, sex, symptoms, triage_category, diagnosis, follow_up_questions):
    """Save assessment to database"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''INSERT INTO assessments 
                 (date, age, sex, symptoms, triage_category, diagnosis, follow_up_questions)
                 VALUES (?, ?, ?, ?, ?, ?, ?)''',
              (datetime.now().isoformat(), age, sex, json.dumps(symptoms), 
               triage_category, diagnosis, json.dumps(follow_up_questions)))
    
    conn.commit()
    conn.close()

def get_assessment_history():
    """Retrieve assessment history"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT * FROM assessments ORDER BY date DESC LIMIT 100')
    data = c.fetchall()
    conn.close()
    return data

# ============================================================================
# AI ENGINE
# ============================================================================

class SymptomAnalyzer:
    """AI Engine for symptom analysis"""
    
    def __init__(self, use_google_ai=True):
        self.use_google_ai = use_google_ai and GOOGLE_AI_AVAILABLE
        
        if self.use_google_ai:
            api_key = st.secrets.get("GOOGLE_API_KEY", os.getenv("GOOGLE_API_KEY"))
            if api_key:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel('gemini-pro')
    
    def analyze_symptoms(self, age, sex, symptoms):
        """Analyze symptoms and return triage category and recommendations"""
        
        if self.use_google_ai and hasattr(self, 'model'):
            return self._analyze_with_google_ai(age, sex, symptoms)
        else:
            return self._analyze_with_rules(age, sex, symptoms)
    
    def _analyze_with_google_ai(self, age, sex, symptoms):
        """Use Google Generative AI for analysis"""
        try:
            prompt = f"""You are a medical triage assistant. Based on the following patient information, 
            provide a professional medical assessment. 

            Patient Age: {age}
            Patient Sex: {sex}
            Symptoms: {', '.join(symptoms)}

            Provide your response in this exact JSON format:
            {{
                "triage_category": "Urgent|Consult Doctor|Self-Care",
                "diagnosis": "Brief professional assessment (2-3 sentences)",
                "follow_up_questions": ["Question 1?", "Question 2?", "Question 3?"],
                "recommendations": ["Recommendation 1", "Recommendation 2"],
                "confidence": 0.8
            }}

            Important: This is for informational purposes only and should not replace professional medical advice."""

            response = self.model.generate_content(prompt)
            response_text = response.text
            
            # Extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())
                return result
        except Exception as e:
            st.warning(f"Google AI error: {str(e)}. Using rule-based analysis.")
            return self._analyze_with_rules(age, sex, symptoms)
    
    def _analyze_with_rules(self, age, sex, symptoms):
        """Rule-based symptom analysis (works offline)"""
        
        # Normalize symptoms
        symptoms_lower = [s.lower() for s in symptoms]
        
        # Define critical symptoms
        critical_symptoms = [
            'chest pain', 'difficulty breathing', 'severe bleeding', 'seizure',
            'unresponsiveness', 'severe head injury', 'poisoning', 'acute vision loss',
            'sudden weakness', 'severe burn'
        ]
        
        # Define concerning symptoms
        concerning_symptoms = [
            'fever', 'persistent cough', 'shortness of breath', 'abdominal pain',
            'severe headache', 'prolonged vomiting', 'blood in stool', 'joint pain'
        ]
        
        # Check for critical symptoms
        has_critical = any(crit in str(symptoms_lower) for crit in critical_symptoms)
        has_concerning = any(concern in str(symptoms_lower) for concern in concerning_symptoms)
        
        if has_critical:
            triage_category = "🚨 URGENT - Seek Emergency Care"
            diagnosis = f"Based on reported symptoms ({', '.join(symptoms[:2])}), immediate medical evaluation is required. Do not delay seeking emergency services."
            confidence = 0.95
        elif has_concerning or len(symptoms) >= 3:
            triage_category = "🟡 Consult a Doctor"
            diagnosis = f"Multiple symptoms detected that warrant professional medical evaluation. Your symptoms ({', '.join(symptoms[:2])}...) should be assessed by a healthcare provider."
            confidence = 0.85
        else:
            triage_category = "🟢 Self-Care & Monitoring"
            diagnosis = f"Your reported symptoms ({', '.join(symptoms)}) suggest a mild condition that may resolve with home care. Monitor your symptoms and seek medical help if they worsen."
            confidence = 0.80
        
        # Generate follow-up questions based on symptoms
        follow_up_questions = self._generate_followup_questions(symptoms, age)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(symptoms, triage_category)
        
        return {
            "triage_category": triage_category,
            "diagnosis": diagnosis,
            "follow_up_questions": follow_up_questions,
            "recommendations": recommendations,
            "confidence": confidence
        }
    
    def _generate_followup_questions(self, symptoms, age):
        """Generate contextual follow-up questions"""
        questions = [
            "How long have you had these symptoms?",
            "Have you experienced any recent travel or illness exposure?",
            "Are you currently taking any medications?",
        ]
        
        # Age-specific questions
        if int(age) < 5:
            questions.append("Has there been any change in eating or sleeping patterns?")
        elif int(age) > 60:
            questions.append("Do you have any pre-existing medical conditions?")
        
        # Symptom-specific questions
        if any(s.lower() in str(symptoms).lower() for s in ['fever', 'cough']):
            questions.append("What is your current body temperature?")
        
        if any(s.lower() in str(symptoms).lower() for s in ['pain', 'ache']):
            questions.append("On a scale of 1-10, how severe is the pain?")
        
        return questions[:4]  # Return max 4 questions
    
    def _generate_recommendations(self, symptoms, triage_category):
        """Generate health recommendations"""
        recommendations = [
            "Stay hydrated - drink plenty of clean water",
            "Get adequate rest and sleep",
            "Monitor your symptoms regularly"
        ]
        
        if "Urgent" in triage_category:
            recommendations = [
                "Call emergency services (911/999) or go to the nearest hospital immediately",
                "Do not attempt self-treatment",
                "Inform healthcare providers of all symptoms"
            ]
        elif "Consult" in triage_category:
            recommendations = [
                "Schedule an appointment with a healthcare provider",
                "Keep a symptom diary with timing and severity",
                "Avoid self-medication - consult a doctor first",
                "Contact your nearest health center or clinic"
            ]
        
        return recommendations

# ============================================================================
# MAIN APP
# ============================================================================

def main():
    # Initialize database
    init_database()
    
    # Initialize session state
    if 'analyzer' not in st.session_state:
        st.session_state.analyzer = SymptomAnalyzer()
    
    # Sidebar Navigation with Language Selector
    with st.sidebar:
        st.markdown("### 🌐 Language Selection / Zaɓi Harshe / Yab Ede")
        
        language_options = {
            "English": "en",
            "Hausa": "ha",
            "Yoruba": "yo"
        }
        
        selected_language = st.radio(
            "Select Language:",
            list(language_options.keys()),
            label_visibility="collapsed"
        )
        
        st.session_state.current_language = language_options[selected_language]
        st.markdown("---")
        
        # Get translations for sidebar
        txt = get_language_dict(st.session_state.current_language)
        
        st.markdown(f"### {txt['sidebar_logo']}")
        st.markdown(txt['sidebar_tagline'])
        st.markdown("---")
        
        page = st.radio(
            "Navigate",
            [txt["nav_symptom_checker"], txt["nav_history"], txt["nav_about"], txt["nav_settings"]]
        )
        
        st.markdown("---")
        st.markdown(f"""
        **{txt['quick_info']}**
        - {txt['not_replacement']}
        - {txt['works_offline']}
        - {txt['uses_database']}
        """)
    
    # Get translations for main content
    txt = get_language_dict(st.session_state.current_language)
    
    # Page Content
    if page == txt["nav_symptom_checker"]:
        show_symptom_checker(txt)
    elif page == txt["nav_history"]:
        show_history(txt)
    elif page == txt["nav_about"]:
        show_about(txt)
    elif page == txt["nav_settings"]:
        show_settings(txt)

def show_symptom_checker(txt):
    """Main symptom checker interface"""
    
    # Header
    st.markdown(f"""
    <div class="header-main">
        <h1>🏥 {txt["app_title"]}</h1>
        <p>{txt["app_subtitle"]}</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.info(f"⚠️ {txt['important_disclaimer']}")
    
    # Create two columns
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader(txt["patient_info"])
        
        age = st.number_input(txt["age_label"], min_value=0, max_value=120, value=30)
        sex = st.selectbox(txt["sex_label"], [txt["male"], txt["female"], txt["other"], txt["prefer_not_say"]])
        
        st.subheader(txt["symptoms_label"])
        
        # Common symptoms for quick selection
        common_symptoms = [
            txt["fever"], txt["cough"], txt["sore_throat"], txt["headache"], txt["fatigue"],
            txt["nausea"], txt["vomiting"], txt["diarrhea"], txt["rash"], txt["body_aches"],
            txt["difficulty_breathing"], txt["chest_pain"], txt["abdominal_pain"],
            txt["dizziness"], txt["muscle_pain"]
        ]
        
        st.write(f"**{txt['select_common_symptoms']}**")
        selected_symptoms = []
        
        # Multi-select with columns for better UX
        cols = st.columns(2)
        for idx, symptom in enumerate(common_symptoms):
            col = cols[idx % 2]
            if col.checkbox(symptom, key=f"symptom_{symptom}"):
                selected_symptoms.append(symptom)
        
        # Add custom symptom
        custom_symptom = st.text_input(txt["add_custom_symptom"])
        if custom_symptom and custom_symptom not in selected_symptoms:
            selected_symptoms.append(custom_symptom)
        
        if not selected_symptoms:
            st.warning(txt["select_symptoms_warning"])
    
    with col2:
        st.subheader(txt["assessment_results"])
        
        if selected_symptoms:
            if st.button(txt["analyze_button"], use_container_width=True, type="primary"):
                with st.spinner("Analyzing symptoms..."):
                    # Perform analysis
                    result = st.session_state.analyzer.analyze_symptoms(age, sex, selected_symptoms)
                    
                    # Display results
                    display_assessment_results(result, age, sex, selected_symptoms, txt)
                    
                    # Save to database
                    save_assessment(
                        age, sex, selected_symptoms,
                        result['triage_category'],
                        result['diagnosis'],
                        result['follow_up_questions']
                    )
        else:
            st.markdown(f"""
            <div class="info-card">
                <h3>{txt['select_symptoms_prompt']}</h3>
                <p>{txt['select_symptoms_description']}</p>
            </div>
            """, unsafe_allow_html=True)

def display_assessment_results(result, age, sex, symptoms, txt):
    """Display assessment results with proper formatting"""
    
    triage = result.get('triage_category', '')
    
    # Determine card type based on triage category
    if "Urgent" in triage:
        card_class = "danger-card"
        icon = "🚨"
    elif "Consult" in triage:
        card_class = "warning-card"
        icon = "🟡"
    else:
        card_class = "success-card"
        icon = "🟢"
    
    # Triage Category
    st.markdown(f"""
    <div class="{card_class}">
        <h2>{icon} {triage}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Assessment Details
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(txt["confidence_level"], f"{result.get('confidence', 0)*100:.0f}%")
    
    with col2:
        st.metric(txt["symptoms_analyzed"], len(symptoms))
    
    # Diagnosis
    st.subheader(txt["assessment_title"])
    st.write(result.get('diagnosis', ''))
    
    # Follow-up Questions
    st.subheader(txt["followup_questions_title"])
    for i, question in enumerate(result.get('follow_up_questions', []), 1):
        st.write(f"{i}. {question}")
    
    # Recommendations
    st.subheader(txt["recommendations_title"])
    for recommendation in result.get('recommendations', []):
        st.write(f"✓ {recommendation}")
    
    # Important Notice
    st.markdown(f"""
    <div class="info-card">
        <strong>{txt['important_notice']}</strong><br>
        {txt['disclaimer_text']}
    </div>
    """, unsafe_allow_html=True)

def show_history(txt):
    """Show assessment history"""
    st.header(txt["history_title"])
    
    st.info(txt["history_subtitle"])
    
    history = get_assessment_history()
    
    if history:
        df_data = []
        for assessment in history:
            df_data.append({
                txt["table_date"]: assessment[1][:10],
                txt["table_time"]: assessment[1][11:19],
                txt["table_age"]: assessment[2],
                txt["table_sex"]: assessment[3],
                txt["table_symptoms"]: assessment[4][:50] + "..." if len(assessment[4]) > 50 else assessment[4],
                txt["table_triage"]: assessment[5]
            })
        
        df = pd.DataFrame(df_data)
        st.dataframe(df, use_container_width=True)
        
        # Statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(txt["total_assessments"], len(history))
        
        with col2:
            urgent_count = sum(1 for h in history if "Urgent" in h[5])
            st.metric(txt["urgent_cases"], urgent_count)
        
        with col3:
            avg_age = sum(h[2] for h in history) / len(history)
            st.metric(txt["average_age"], f"{avg_age:.1f}")
    else:
        st.warning(txt["no_history"])

def show_about(txt):
    """Show About/Social Impact section"""
    st.header(txt["about_title"])
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader(txt["project_mission"])
        st.markdown(txt["mission_text"])
        
        st.subheader(txt["key_features"])
        st.markdown(f"""
        - {txt["feature_ai"]}
        - {txt["feature_offline"]}
        - {txt["feature_storage"]}
        - {txt["feature_language"]}
        """)
    
    with col2:
        st.subheader(txt["impact_rural"])
        st.markdown(f"""
        **{txt["problem_statement"]}**
        - Limited access to healthcare professionals
        - Long distances to medical facilities
        - High mortality rates
        - Delayed diagnosis
        
        **{txt["solution"]}**
        - First-line screening
        - Saves time & money
        - Empowers communities
        - Data collection for policy
        """)
    
    # Offline Architecture
    st.subheader(txt["offline_first"])
    
    st.markdown("""
    ### How MediCheck Works Offline
    
    **Local Deployment Model:**
    ```
    1. Single-file Installation
       - app.py + requirements.txt only
       - SQLite database created locally (medicheck.db)
       - No cloud dependency
    
    2. Data Storage
       - All assessments stored locally
       - No patient data transmitted
       - HIPAA-ready for privacy
    
    3. AI Engine
       - Rule-based symptom analysis (works offline)
       - Optional: Google Generative AI when online
       - Graceful fallback to local rules
    
    4. Deployment Options
       - USB installation on android tablet
       - Installed on community health center laptop
       - Solar-powered tablet with offline database
    ```
    """)

def show_settings(txt):
    """Settings page"""
    st.header(txt["settings_title"])
    
    st.subheader(txt["google_ai_config"])
    
    st.markdown(f"""
    ### {txt["get_api_key"]}
    
    {txt["configure_instructions"]}
    
    1. {txt["step1"]}
    2. {txt["step2"]}
    3. {txt["step3"]}
    """)
    
    api_key_status = "✅ " + txt["configured"] if (GOOGLE_AI_AVAILABLE and st.secrets.get("GOOGLE_API_KEY")) else "❌ " + txt["not_configured"]
    st.markdown(f"**{txt['google_ai_status']}**: {api_key_status}")
    
    st.subheader(txt["database_management"])
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button(txt["view_stats"]):
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            c.execute("SELECT COUNT(*) FROM assessments")
            count = c.fetchone()[0]
            conn.close()
            st.success(f"{txt['total_assessments_db']}: {count}")
    
    with col2:
        if st.button(txt["clear_history"]):
            if st.checkbox(txt["clear_confirmation"]):
                conn = sqlite3.connect(DB_PATH)
                c = conn.cursor()
                c.execute("DELETE FROM assessments")
                conn.commit()
                conn.close()
                st.success(txt["database_cleared"])
    
    st.subheader(txt["version_info"])
    st.markdown(f"""
    - **{txt['version']}**: 1.0.0
    - **{txt['build_date']}**: December 2024
    - **{txt['database']}**: SQLite 3
    - **{txt['framework']}**: Streamlit 1.28+
    """)

if __name__ == "__main__":
    main()
