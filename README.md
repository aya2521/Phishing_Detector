# 🛡️ PHISHGUARD

### AI-Powered Phishing Email Detection System

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/CYBERSECURITY-101D2B?style=for-the-badge&logo=hackthebox&logoColor=36A6A0](https://img.shields.io/badge/CYBERSECURITY-101D2B?style=for-the-badge\&logo=hackthebox\&logoColor=36A6A0)"/>
&#x20; \<img src="[https://img.shields.io/badge/MACHINE_LEARNING-173B4D?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/MACHINE_LEARNING-173B4D?style=for-the-badge\&logo=python\&logoColor=white)"/>
&#x20; \<img src="[https://img.shields.io/badge/PYTHON-245568?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/PYTHON-245568?style=for-the-badge\&logo=python\&logoColor=white)"/>
\</p>

\<p align="center">
&#x20; \<i>Investigate suspicious emails. Detect digital threats. Stay protected.\</i>
\</p>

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

\<p>
\<img src="[https://img.shields.io/badge/Python-173B4D?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-173B4D?style=flat-square\&logo=python\&logoColor=white)"/>
\<img src="[https://img.shields.io/badge/Streamlit-173B4D?style=flat-square&logo=streamlit&logoColor=white](https://img.shields.io/badge/Streamlit-173B4D?style=flat-square\&logo=streamlit\&logoColor=white)"/>
\<img src="[https://img.shields.io/badge/FastAPI-173B4D?style=flat-square&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-173B4D?style=flat-square\&logo=fastapi\&logoColor=white)"/>
\<img src="[https://img.shields.io/badge/Scikit--learn-173B4D?style=flat-square&logo=scikitlearn&logoColor=white](https://img.shields.io/badge/Scikit--learn-173B4D?style=flat-square\&logo=scikitlearn\&logoColor=white)"/>
\<img src="[https://img.shields.io/badge/Pandas-173B4D?style=flat-square&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-173B4D?style=flat-square\&logo=pandas\&logoColor=white)"/>
\<img src="[https://img.shields.io/badge/Git-173B4D?style=flat-square&logo=git&logoColor=white](https://img.shields.io/badge/Git-173B4D?style=flat-square\&logo=git\&logoColor=white)"/>
\</p>

---

## 🧠 HOW IT WORKS

The detection process follows a series of analysis steps:

```text
       ┌──────────────────────┐
       │    EMAIL INPUT       │
       │ Subject / Sender     │
       │ Email Content        │
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │   FEATURE EXTRACTION │
       │ Links / Attachments  │
       │ Urgency Indicators   │
       │ Email Characteristics│
       └──────────┬───────────┘
                  │
                  ▼
       ┌──────────────────────┐
       │   ML CLASSIFICATION  │
       │  Trained Model       │
       └──────────┬───────────┘
                  │
          ┌───────┴───────┐
          ▼               ▼
    ┌───────────┐   ┌───────────┐
    │ LEGITIMATE│   │ PHISHING  │
    └───────────┘   └───────────┘
          │               │
          └───────┬───────┘
                  ▼
       ┌──────────────────────┐
       │   ANALYSIS RESULTS   │
       │   Detection Report   │
       └──────────────────────┘
```

## 📊 DATASET & FEATURES

The project uses email-related features to support phishing classification.

| Feature          | Description                                 |
| ---------------- | ------------------------------------------- |
| `subject`        | Email subject                               |
| `sender`         | Sender information                          |
| `email_text`     | Email body/content                          |
| `has_link`       | Indicates whether the email contains a link |
| `has_attachment` | Indicates whether an attachment exists      |
| `urgency_flag`   | Identifies urgency-related indicators       |
| `label`          | Classification target                       |

The classification target distinguishes between legitimate and phishing emails.

---

## 🖥️ APPLICATION INTERFACE

The application is designed to provide an accessible experience for email analysis.

### Main Interface

\<!-- Add your dashboard screenshot here -->

\<p align="center">   \<i>Dashboard screenshot coming soon.\</i> \</p>

### Email Analysis

\<!-- Add your email analysis screenshot here -->

### Detection Results

\<!-- Add your results page screenshot here -->

---

## 🚀 GETTING STARTED

### Prerequisites

Make sure you have installed:

- Python 3.10 or later (depending on project dependencies).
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

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the application

For the Streamlit interface:

```bash
streamlit run app.py
```

For the FastAPI backend, if configured:

```bash
uvicorn main:app --reload
```

> Adjust the entry-point filenames according to the actual project structure.

---

## 📁 PROJECT STRUCTURE

```text
Phishing_Detector/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── dataset/
│   └── email_dataset.csv
│
├── models/
│   └── trained_model.pkl
│
├── utils/
│   └── ...
│
└── screenshots/
    └── ...
```

*This is a suggested structure; adapt it to match the actual repository.*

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

Its predictions should not be considered a guarantee that an email is safe or malicious. Users should always exercise caution when interacting with suspicious emails, links, and attachments.

---

## 👩‍💻 AUTHOR

**Aya Chokri**

Computer Science Student | Software Development | Cybersecurity Enthusiast

\<p> \<a href="[https://github.com/ayaachokri](https://github.com/ayaachokri)"> \<img src="[https://img.shields.io/badge/GitHub-ayaachokri-101D2B?style=for-the-badge&logo=github&logoColor=white](https://img.shields.io/badge/GitHub-ayaachokri-101D2B?style=for-the-badge\&logo=github\&logoColor=white)"/> \</a> \</p>

---

\<p align="center">
&#x20; \<img src="[https://capsule-render.vercel.app/api?type=rect&height=2&color=36A6A0](https://capsule-render.vercel.app/api?type=rect\&height=2\&color=36A6A0)" width="100%"/>
&#x20; \<br/>
&#x20; \<b>🛡️ PHISHGUARD — TRUST NOTHING. VERIFY EVERYTHING.\</b>
&#x20; \<br/>
&#x20; \<i>Cybersecurity starts with awareness.\</i>
\</p>
