<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:070B14,50:0F2922,100:00D4AA&height=210&section=header&text=CyDetect&fontSize=54&fontColor=FFFFFF&fontAlignY=38&desc=ML-Powered%20Email%20Phishing%20%26%20Malicious%20Threat%20Detection&descAlignY=58&descSize=16" width="100%" alt="CyDetect Banner"/>

<p>
  <strong>A real-time email security web app combining Scikit-learn Random Forest classification, TF-IDF + NLTK preprocessing, and 6-feature threat extraction across Safe, Phishing, Malware, BEC, and Spam emails.</strong>
</p>

<p>
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+"/>
  <img src="https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask"/>
  <img src="https://img.shields.io/badge/ML-Scikit--learn%20%2B%20NLTK-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="Scikit-learn"/>
  <img src="https://img.shields.io/badge/License-MIT-00D4AA?style=for-the-badge" alt="MIT License"/>
</p>

<p>
  <a href="#-overview">Overview</a> &bull;
  <a href="#-threat-categories--features">Detection</a> &bull;
  <a href="#-architecture">Architecture</a> &bull;
  <a href="#-api-endpoints">API</a> &bull;
  <a href="#-quick-start">Quick Start</a> &bull;
  <a href="#-project-structure">Structure</a>
</p>

</div>

---

## 🎯 Overview

**CyDetect** is a machine learning–powered email security dashboard built with **Flask**, **Scikit-learn**, and **NLTK**. Paste any suspicious email to get an instant multi-class threat verdict, confidence score, severity badge, feature breakdown, and recommended response action.

---

## ✨ Threat Categories &amp; Features

| Category | Severity | Recommended Action |
| :--- | :---: | :--- |
| ✅ **Safe** | Low | No action required |
| 📧 **Spam** | Medium | Unsubscribe or block the sender |
| 🎣 **Phishing** | High | Do not click any links; report as phishing |
| 🦠 **Malware** | Critical | Do not open attachments; delete immediately |
| 💼 **BEC (Business Email Compromise)** | Critical | Verify via secondary channel (phone); notify IT |

### Extracted Signal Features (6 Manual + TF-IDF)
1. **URL Count** — Embedded HTTP/HTTPS links
2. **Phishing Keywords** — `urgent`, `verify`, `account`, `suspend`, `login`, `password`
3. **Malware Markers** — `.zip`, `.exe`, `.scr`, `.js`, `attachment`, `download`, `installed`
4. **BEC Indicators** — `wire transfer`, `confidential`, `ceo`, `president`, `swift code`
5. **Spam Markers** — `winner`, `congratulations`, `free`, `claim`, `gift card`, `unlimited`
6. **Special Character Density** — Count of `@#$%^&*!` symbols
7. **TF-IDF Vectors** — Up to 2,000 lemmatized NLP features (`WordNetLemmatizer` + stopword removal)

---

## 🏗️ Architecture

```mermaid
flowchart LR
    EM["Email Text Input"] --> PP["NLTK Preprocessing (Lowercase, Stopwords, Lemmatize)"]
    EM --> FX["6 Manual Threat Features (URLs, Keywords, Symbols)"]
    PP --> TF["TF-IDF Vectorizer (vectorizer.joblib)"]
    TF --> MRG["Feature Merge (np.hstack)"]
    FX --> MRG
    MRG --> RF["Random Forest Model (classifier.joblib)"]
    RF --> API["Flask JSON Response (Type, Confidence, Severity, Action)"]
```

---

## 🔌 API Endpoints

### `POST /predict`

```json
{
  "content": "Urgent: Your account is suspended. Login to verify: http://secure-login.net"
}
```

**Response:**
```json
{
  "result": "Phishing",
  "confidence": "98.50%",
  "severity": "High",
  "recommended_action": "Do not click any links. Report as phishing.",
  "color": "#00f2ff",
  "is_phishing": true,
  "features": { "urls": 1, "phish_tags": 4, "malware_tags": 0, "bec_tags": 0, "spam_tags": 0, "special_chars": 0 }
}
```

### `GET /stats`
Returns serialized model training statistics from `model_stats.joblib`.

---

## 🛠️ Tech Stack

- **Backend &amp; ML**: Python 3.9+, Flask, Scikit-learn (`RandomForestClassifier`, `TfidfVectorizer`), NLTK, NumPy, Pandas, Joblib
- **Frontend**: HTML5, CSS3, JavaScript, Chart.js, Font Awesome 6.4

---

## 🚀 Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/Vrishinram/CyDetect.git
cd CyDetect

# 2. Set up virtual environment & dependencies
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install flask scikit-learn nltk numpy pandas joblib

# 3. (Optional) Retrain the Random Forest model
python train_model.py

# 4. Run Flask server (http://localhost:5000)
python app.py
```

---

## 📁 Project Structure

```text
CyDetect/
├── app.py                   # Flask server & /predict, /stats API
├── train_model.py           # Synthetic dataset, feature extraction & RF training
├── classifier.joblib        # Trained Random Forest model
├── vectorizer.joblib        # Fitted TF-IDF vectorizer
├── model_stats.joblib       # Model evaluation stats & label map
├── phishing_data.csv        # Training dataset
├── templates/index.html     # Web dashboard UI
└── static/css/style.css     # Dashboard styles
```

---

## 📄 License

Distributed under the **MIT License**. Always use multi-layered security controls alongside ML-based email screening.

---

<div align="center">

<p><strong>Built with 🔍 by Vrishin Ram K</strong></p>

<p>
  <a href="https://github.com/Vrishinram"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" alt="GitHub"/></a>
  <a href="https://linkedin.com/in/vrishin-ram-k"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="https://portfolio-vrishinrams-projects.vercel.app"><img src="https://img.shields.io/badge/Portfolio-00D4AA?style=for-the-badge&logo=googlechrome&logoColor=black" alt="Portfolio"/></a>
</p>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:070B14,50:0F2922,100:00D4AA&height=90&section=footer" width="100%" alt="Footer Wave"/>

</div>
