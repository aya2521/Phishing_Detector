# 🛡️ PHISHGUARD
### AI-Powered Phishing Email Detection System

![Cybersecurity](https://img.shields.io/badge/CYBERSECURITY-101D2B?style=for-the-badge&logo=hackthebox&logoColor=36A6A0)
![Machine Learning](https://img.shields.io/badge/MACHINE_LEARNING-173B4D?style=for-the-badge&logo=python&logoColor=white)
![Python](https://img.shields.io/badge/PYTHON-245568?style=for-the-badge&logo=python&logoColor=white)

*Investigate suspicious emails. Detect digital threats. Stay protected.*

---

## 🔎 CASE OVERVIEW

PhishGuard is a cybersecurity project designed to identify potentially malicious emails using machine learning and email analysis.

The system analyzes email characteristics and content to determine whether a message is legitimate or potentially a phishing attempt.

Its goal is to make phishing detection more accessible through an intuitive interface while helping users better understand common email-based cyber threats.

## 🎯 PROJECT OBJECTIVES

- Detect potentially fraudulent and malicious emails.
- Analyze email content and suspicious characteristics.
- Identify phishing indicators such as suspicious links and urgent language.
- Present detection results in an understandable format.
- Raise awareness about phishing attacks and email security.

---

## ⚙️ TECHNOLOGIES & TOOLS

![Python](https://img.shields.io/badge/Python-173B4D?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-173B4D?style=flat-square&logo=streamlit&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-173B4D?style=flat-square&logo=fastapi&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-173B4D?style=flat-square&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-173B4D?style=flat-square&logo=pandas&logoColor=white)
![Git](https://img.shields.io/badge/Git-173B4D?style=flat-square&logo=git&logoColor=white)

---

## 🧠 HOW IT WORKS

The detection process follows a series of analysis steps:

```text
       ┌──────────────────────┐
       │      EMAIL INPUT     │
       │  Subject / Sender    │
       │    Email Content     │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │  FEATURE EXTRACTION  │
       │  Links / Attachments │
       │  Urgency Indicators  │
       │  Email Characteristics│
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │   ML CLASSIFICATION  │
       │    Trained Model     │
       └──────────┬───────────┘
                  │
          ┌───────┴───────┐
          ▼               ▼
    ┌───────────┐   ┌───────────┐
    │ LEGITIMATE│   │ PHISHING  │
    └───────────┘   └───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │   ANALYSIS RESULTS   │
       │   Detection Report   │
       └──────────────────────┘
```

---

## 📊 DATASET & FEATURES

The project uses the following email-related features:

| Feature | Description |
|---|---|
| `subject` | Email subject |
| `sender` | Sender information |
| `email_text` | Email body/content |
| `has_link` | Indicates whether the email contains a link |
| `has_attachment` | Indicates whether an attachment exists |
| `urgency_flag` | Identifies urgency-related indicators |
| `label` | Classification target |

The classification target distinguishes between legitimate and phishing emails.

---

## 🖥️ APPLICATION INTERFACE

### Main Dashboard
*Screenshot coming soon.*

### Email Analysis
*Screenshot coming soon.*

### Detection Results
*Screenshot coming soon.*

---

## 🚀 GETTING STARTED

### Prerequisites

- Python 3.10 or later.
- Git.
- pip.

### 1. Clone the repository

```bash
git clone https://github.com/ayaachokri/Phishing_Detector.git
```

### 2. Navigate to the project directory

```bash
cd Phishing_Detector
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Launch the application

For the Streamlit interface, if this is the current entry point:

```bash
streamlit run app.py
```

For a configured FastAPI backend:

```bash
uvicorn main:app --reload
```

---

## 📁 PROJECT STRUCTURE

```text
Phishing_Detector/
│
├── dataset/
├── models/
├── utils/
├── screenshots/
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

*Illustrative structure — update it to match the actual repository.*

---

## 🔮 FUTURE IMPROVEMENTS

- [ ] Improve model accuracy and evaluation.
- [ ] Add more advanced email-content analysis.
- [ ] Integrate URL reputation analysis.
- [ ] Expand the detection explanation system.
- [ ] Complete the mobile application interface.
- [ ] Improve the user experience and reporting dashboard.

---

## ⚠️ DISCLAIMER

PhishGuard is an educational cybersecurity project intended to demonstrate phishing detection concepts.

Its predictions are not a guarantee that an email is safe or malicious. Users should always exercise caution when interacting with suspicious emails, links, and attachments.

---

## 👩‍💻 AUTHOR

**Aya Chokri**

Computer Science Student | Software Development | Cybersecurity Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-ayaachokri-101D2B?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ayaachokri)

---

**🛡️ PHISHGUARD — TRUST NOTHING. VERIFY EVERYTHING.**

*Cybersecurity starts with awareness.*