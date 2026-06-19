# MediCheck Multi-Language Integration Guide
## How to Add Hausa & Yoruba Support to Your App

**Status**: Ready to integrate
**Languages**: English, Hausa, Yoruba
**Estimated Integration Time**: 30-45 minutes

---

## 📋 Quick Start (5 steps)

### Step 1: Copy the Language File
Place `languages.py` in your project folder (same directory as `app.py`)

```
medicheck-app/
├── app.py
├── languages.py          ← NEW
├── requirements.txt
└── ...
```

### Step 2: Add Import to app.py
Add this at the top of `app.py` (after other imports):

```python
from languages import get_language_dict, get_available_languages
```

### Step 3: Initialize Language in main()
Add this in your `main()` function, in the sidebar section:

```python
def main():
    # ... existing code ...
    
    with st.sidebar:
        st.markdown("### 🌐 Language / Harshe / Ede")
        
        language_name = st.radio(
            "Select Language:",
            list(get_available_languages().keys()),
            label_visibility="collapsed"
        )
        
        # Store in session state
        st.session_state.current_language = get_available_languages()[language_name]
        
        # Get translation dictionary
        txt = get_language_dict(st.session_state.current_language)
```

### Step 4: Initialize Session State
Add this before the `main()` function call:

```python
if 'current_language' not in st.session_state:
    st.session_state.current_language = "en"
```

### Step 5: Replace Text Throughout App
Replace hardcoded strings with `txt["key"]` references

**Before:**
```python
st.title("MediCheck - Symptom Assessment Tool")
age = st.number_input("Age (years)")
sex = st.selectbox("Sex", ["Male", "Female", "Other"])
```

**After:**
```python
txt = get_language_dict(st.session_state.current_language)
st.title(txt["app_title"])
age = st.number_input(txt["age_label"])
sex = st.selectbox(txt["sex_label"], [txt["male"], txt["female"], txt["other"]])
```

---

## 🔧 Detailed Integration Steps

### 1. Update Main Header

**Location**: `show_symptom_checker()` function

**Original Code**:
```python
st.markdown("""
<div class="header-main">
    <h1>🏥 MediCheck - Symptom Assessment Tool</h1>
    <p>AI-Powered Health Triage for Rural Communities</p>
</div>
""", unsafe_allow_html=True)
```

**Updated Code**:
```python
def show_symptom_checker(txt):
    st.markdown(f"""
    <div class="header-main">
        <h1>🏥 {txt["app_title"]}</h1>
        <p>{txt["app_subtitle"]}</p>
    </div>
    """, unsafe_allow_html=True)
```

### 2. Update Patient Input Form

**Location**: `show_symptom_checker()` - left column

**Original**:
```python
st.subheader("👤 Patient Information")
age = st.number_input("Age (years)", min_value=0, max_value=120, value=30)
sex = st.selectbox("Sex", ["Male", "Female", "Other", "Prefer not to say"])
st.subheader("🩺 Symptoms")
common_symptoms = ["Fever", "Cough", "Sore throat", ...]
```

**Updated**:
```python
def show_symptom_checker(txt):
    st.subheader(txt["patient_info"])
    age = st.number_input(txt["age_label"], min_value=0, max_value=120, value=30)
    sex = st.selectbox(txt["sex_label"], [txt["male"], txt["female"], txt["other"], txt["prefer_not_say"]])
    st.subheader(txt["symptoms_label"])
    common_symptoms = [
        txt["fever"], txt["cough"], txt["sore_throat"],
        txt["headache"], txt["fatigue"], txt["nausea"],
        # ... add all others using txt["key"]
    ]
```

### 3. Update Symptom Selection

**Location**: Symptom checkboxes

**Original**:
```python
for idx, symptom in enumerate(common_symptoms):
    col = cols[idx % 2]
    if col.checkbox(symptom, key=f"symptom_{symptom}"):
        selected_symptoms.append(symptom)
```

**Updated** (Already works fine - just use translated symptom list)

### 4. Update Analysis Results Display

**Location**: `display_assessment_results()` function

**Original**:
```python
def display_assessment_results(result, age, sex, symptoms):
    triage = result.get('triage_category', '')
    
    st.markdown(f"""
    <div class="{card_class}">
        <h2>{icon} {triage}</h2>
    </div>
    """, unsafe_allow_html=True)
```

**Updated**:
```python
def display_assessment_results(result, age, sex, symptoms, txt):
    triage = result.get('triage_category', '')
    
    st.markdown(f"""
    <div class="{card_class}">
        <h2>{icon} {triage}</h2>
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader(txt["assessment_title"])
    st.write(result.get('diagnosis', ''))
    
    st.subheader(txt["followup_questions_title"])
    for i, question in enumerate(result.get('follow_up_questions', []), 1):
        st.write(f"{i}. {question}")
    
    st.subheader(txt["recommendations_title"])
    for recommendation in result.get('recommendations', []):
        st.write(f"✓ {recommendation}")
```

### 5. Update History Page

**Location**: `show_history()` function

**Original**:
```python
def show_history():
    st.header("📊 Assessment History")
    st.info("View all previous symptom assessments stored locally on your device.")
    
    history = get_assessment_history()
    if history:
        df_data = []
        for assessment in history:
            df_data.append({
                "Date": assessment[1][:10],
                "Time": assessment[1][11:19],
                # ...
            })
```

**Updated**:
```python
def show_history(txt):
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
```

### 6. Update About Page

**Location**: `show_about()` function

```python
def show_about(txt):
    st.header(txt["about_title"])
    st.subheader(txt["project_mission"])
    st.markdown(txt["mission_text"])
    
    st.subheader(txt["impact_rural"])
    st.markdown(txt["problem_statement"] + "...")
```

### 7. Update Settings Page

**Location**: `show_settings()` function

```python
def show_settings(txt):
    st.header(txt["settings_title"])
    st.subheader(txt["google_ai_config"])
    
    st.markdown(f"""
    ### {txt["get_api_key"]}
    
    {txt["configure_instructions"]}
    
    1. {txt["step1"]}
    2. {txt["step2"]}
    3. {txt["step3"]}
    """)
    
    api_key_status = "✅ " + txt["configured"] if GOOGLE_AI_AVAILABLE else "❌ " + txt["not_configured"]
    st.markdown(f"**{txt['google_ai_status']}**: {api_key_status}")
```

### 8. Update Function Calls in main()

**Change all function calls to pass `txt` parameter:**

**Before**:
```python
if page == "🔍 Symptom Checker":
    show_symptom_checker()
elif page == "📊 History":
    show_history()
elif page == "ℹ️ About Project":
    show_about()
elif page == "🛠️ Settings":
    show_settings()
```

**After**:
```python
txt = get_language_dict(st.session_state.current_language)

if page == txt["nav_symptom_checker"]:
    show_symptom_checker(txt)
elif page == txt["nav_history"]:
    show_history(txt)
elif page == txt["nav_about"]:
    show_about(txt)
elif page == txt["nav_settings"]:
    show_settings(txt)
```

---

## 🎯 Complete Integration Example

Here's a minimal example showing the integration:

```python
# app.py - Simplified example with multi-language support

import streamlit as st
from languages import get_language_dict, get_available_languages

# Initialize session state
if 'current_language' not in st.session_state:
    st.session_state.current_language = "en"

def main():
    # Page config
    st.set_page_config(
        page_title="MediCheck",
        page_icon="🏥",
        layout="wide"
    )
    
    # Sidebar with language selector
    with st.sidebar:
        st.markdown("### 🌐 Language / Harshe / Ede")
        language_name = st.radio(
            "Select Language:",
            list(get_available_languages().keys()),
            label_visibility="collapsed"
        )
        st.session_state.current_language = get_available_languages()[language_name]
        st.divider()
        
        # Get translations
        txt = get_language_dict(st.session_state.current_language)
        
        # Navigation
        page = st.radio("Navigate", [
            txt["nav_symptom_checker"],
            txt["nav_history"],
            txt["nav_about"],
            txt["nav_settings"]
        ])
    
    # Get translations again for main content
    txt = get_language_dict(st.session_state.current_language)
    
    # Main content
    if page == txt["nav_symptom_checker"]:
        show_symptom_checker(txt)
    elif page == txt["nav_history"]:
        show_history(txt)
    elif page == txt["nav_about"]:
        show_about(txt)
    elif page == txt["nav_settings"]:
        show_settings(txt)

def show_symptom_checker(txt):
    st.title(txt["app_title"])
    st.write(txt["app_subtitle"])
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader(txt["patient_info"])
        age = st.number_input(txt["age_label"], min_value=0, max_value=120)
        sex = st.selectbox(txt["sex_label"], [txt["male"], txt["female"], txt["other"]])
        
        st.subheader(txt["symptoms_label"])
        symptoms = [txt["fever"], txt["cough"], txt["sore_throat"]]
        selected = st.multiselect(txt["select_common_symptoms"], symptoms)
    
    with col2:
        st.subheader(txt["assessment_results"])
        if st.button(txt["analyze_button"]):
            st.success(f"{txt['consult_label']}")

def show_history(txt):
    st.header(txt["history_title"])
    st.info(txt["history_subtitle"])

def show_about(txt):
    st.header(txt["about_title"])
    st.subheader(txt["project_mission"])

def show_settings(txt):
    st.header(txt["settings_title"])
    st.subheader(txt["google_ai_config"])

if __name__ == "__main__":
    main()
```

---

## 🧪 Testing the Integration

### Test 1: Language Switching
```
1. Run the app
2. Click language selector
3. Choose "Hausa"
4. Verify all text changes to Hausa
5. Repeat for Yoruba
6. Go back to English
```

### Test 2: Functionality with Different Languages
```
1. Select Hausa
2. Input patient data
3. Select symptoms
4. Click analyze
5. Verify results display in Hausa
6. Check history shows Hausa text
```

### Test 3: Character Encoding
```
1. Check that special characters display correctly (ẹ, ọ, ṣ, etc.)
2. Test on different browsers (Chrome, Firefox, Safari)
3. Test on mobile devices
4. Verify clipboard copy/paste works
```

### Test 4: Database & Persistence
```
1. Create assessment in English
2. Switch to Hausa
3. View history - should show data from English assessment
4. Switch back to English
5. Verify data is still there
```

---

## 📝 Adding More Languages

To add a new language (e.g., Igbo):

### 1. Add to languages.py:

```python
TRANSLATIONS = {
    "en": { ... },
    "ha": { ... },
    "yo": { ... },
    "ig": {  # NEW LANGUAGE
        "app_title": "MediCheck - Nyocha Mgbalo Ọrịa",
        "app_subtitle": "AI-Ike Ngwọta Mma Mma maka Mpaghara",
        # ... add all 100+ keys ...
    }
}
```

### 2. Update available languages:

```python
def get_available_languages() -> dict:
    return {
        "English": "en",
        "Hausa": "ha",
        "Yoruba": "yo",
        "Igbo": "ig"  # NEW
    }
```

### 3. No other code changes needed!

The language selector will automatically show the new language.

---

## 🌍 Translation Keys Reference

All 100+ keys available in `languages.py`:

| Category | Keys | Count |
|----------|------|-------|
| General | app_title, app_subtitle, language | 3 |
| Sidebar | sidebar_logo, nav_*, quick_info | 8 |
| Forms | patient_info, age_label, sex_label | 20 |
| Symptoms | fever, cough, sore_throat, etc. | 15 |
| Results | assessment_*, confidence_*, triage_* | 15 |
| Buttons | analyze_button, select_*, warnings | 5 |
| Recommendations | rec_hydrate, rec_rest, etc. | 10 |
| History | history_*, table_*, statistics | 10 |
| About | about_*, mission_*, features | 10 |
| Settings | settings_*, google_*, database_* | 15 |

**Total**: 111 translation keys

---

## 🐛 Troubleshooting

### Issue: Language selector not showing
**Solution**: 
```python
# Make sure this is in main()
language_name = st.radio(
    "Select Language:",
    list(get_available_languages().keys()),
    label_visibility="collapsed"  # Important!
)
```

### Issue: Text not changing when language changes
**Solution**:
```python
# Make sure txt is retrieved AFTER language selection
txt = get_language_dict(st.session_state.current_language)
# Use txt throughout the rest of the code
```

### Issue: Characters displaying as boxes
**Solution**: 
- Ensure file is saved as UTF-8 (not ANSI)
- Check browser supports Unicode (all modern browsers do)
- Verify Streamlit version is 1.28+

### Issue: Some text still in English
**Solution**: 
- Search for hardcoded text in app.py
- Replace with `txt["key"]` reference
- Use Ctrl+F to find missing strings

---

## ✅ Deployment Checklist

- [ ] `languages.py` file copied to project folder
- [ ] Import statement added to `app.py`
- [ ] Session state initialization added
- [ ] Language selector added to sidebar
- [ ] All page functions updated with `txt` parameter
- [ ] All hardcoded strings replaced with `txt["key"]`
- [ ] Functions called with correct `txt` parameter
- [ ] Tested all 3 languages
- [ ] Verified character encoding (UTF-8)
- [ ] Tested on mobile devices
- [ ] Updated requirements.txt (no new dependencies!)
- [ ] Tested database persistence across language switches
- [ ] Committed to GitHub

---

## 📊 Language Statistics

**English**: 100% complete
**Hausa**: 100% complete  
**Yoruba**: 100% complete

**Total Strings**: 111
**Total Languages**: 3
**Coverage**: 100%

---

## 🚀 Deployment

Once integrated, no special deployment needed!

```bash
# Push updated code to GitHub
git add .
git commit -m "Add multi-language support (English, Hausa, Yoruba)"
git push origin main

# Streamlit Cloud automatically redeploys
# Language selector appears automatically in sidebar
```

Users in Bauchi, Jigawa, Lagos, and beyond can now use MediCheck in their native language!

---

**Integration Complete!** ✅
After following these steps, your MediCheck app will be fully multi-lingual.

For questions, refer to the code comments in `languages.py` or the example implementation above.
