# CyDetect - Advanced AI Phishing Detection System

<img src="https://img.shields.io/badge/Python-3.9+-blue" alt="Python">
<img src="https://img.shields.io/badge/Flask-Latest-lightgrey" alt="Flask">
<img src="https://img.shields.io/badge/ML-Scikit--learn-orange" alt="Scikit-learn">
<img src="https://img.shields.io/badge/License-MIT-green" alt="License">

## Overview

**CyDetect** is a state-of-the-art machine learning-powered email security system that detects and classifies multiple threat types in real-time. Built with Flask and advanced NLP techniques, CyDetect analyzes emails to identify:

- 🎣 **Phishing Attempts** - Suspicious login/credential requests
- 🦠 **Malware** - Dangerous attachments and executable threats
- 💼 **Business Email Compromise (BEC)** - Financial fraud and impersonation attacks
- 📧 **Spam** - Unwanted marketing and promotional content
- ✅ **Safe Emails** - Legitimate communication

## Features

✨ **Advanced ML Classification**
- Random Forest classifier trained on comprehensive threat dataset
- TF-IDF vectorization for text feature extraction
- Multi-feature extraction including URL analysis, keyword detection, and pattern recognition

🎯 **Real-Time Detection**
- Instant email classification on submission
- Detailed threat metadata and actionable recommendations
- Color-coded severity levels (Low, Medium, High, Critical)

🖥️ **Modern Web Dashboard**
- Clean, intuitive UI built with modern CSS
- Session history tracking
- Visual threat statistics and analytics
- Responsive design for all devices

📊 **Comprehensive Security Analysis**
- Feature extraction for phishing keywords, malware markers, BEC indicators, and spam patterns
- URL counting and analysis
- NLTK-based text preprocessing with lemmatization and stopword removal
- Model performance statistics

## Installation

### Prerequisites
- Python 3.9 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/CyDetect.git
cd CyDetect
```

2. **Create a virtual environment** (optional but recommended)
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install flask scikit-learn nltk numpy pandas joblib
```

4. **Download NLTK data**
The application will automatically download required NLTK resources on first run.

## Usage

### Running the Application

Start the Flask development server:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

### Training the Model

To retrain the model with new data:
```bash
python train_model.py
```

This will:
- Load training data from `phishing_data.csv`
- Preprocess and extract features
- Train the Random Forest classifier
- Save model artifacts (`classifier.joblib`, `vectorizer.joblib`, `model_stats.joblib`)

## Project Structure

```
CyDetect/
├── app.py                    # Flask application and API endpoints
├── train_model.py           # ML model training script
├── classifier.joblib        # Trained Random Forest model
├── vectorizer.joblib        # TF-IDF vectorizer
├── model_stats.joblib       # Model performance statistics
├── phishing_data.csv        # Training dataset
├── templates/
│   └── index.html           # Web UI dashboard
├── static/
│   └── css/
│       └── style.css        # Dashboard styling
└── README.md                # This file
```

## Model Details

### Classification Categories
- **Safe**: Legitimate emails (No action required)
- **Phishing**: Credential harvesting attempts (High severity)
- **Malware**: Malicious attachments/code (Critical severity)
- **BEC**: Business Email Compromise/Impersonation (Critical severity)
- **Spam**: Unsolicited marketing/promotional content (Medium severity)

### Feature Extraction
The system extracts 6 key features:
1. **URL Count** - Number of embedded links
2. **Phishing Keywords** - Urgency, verification, login requests
3. **Malware Markers** - Executable files, attachments
4. **BEC Indicators** - Financial terms, impersonation language
5. **Spam Markers** - Promotional keywords, giveaways
6. **TF-IDF Features** - Text vectorization features

### Text Preprocessing
- Lowercase conversion
- Special character removal
- Stopword filtering (English)
- Word lemmatization using WordNet

## API Endpoints

### POST `/predict`
Analyzes email content and returns threat classification.

**Request Body:**
```json
{
  "email_text": "Your email content here"
}
```

**Response:**
```json
{
  "prediction": "Phishing",
  "severity": "High",
  "action": "Do not click any links. Report as phishing.",
  "color": "#00f2ff"
}
```

## Technology Stack

| Component | Technology |
|-----------|-----------|
| **Backend** | Flask (Python) |
| **ML Framework** | Scikit-learn |
| **Data Processing** | Pandas, NumPy |
| **NLP** | NLTK |
| **Model Serialization** | Joblib |
| **Frontend** | HTML5, CSS3, JavaScript |
| **Icons** | Font Awesome 6.4 |
| **Charts** | Chart.js |
| **Visualization** | CSS Grid |

## Performance

The model provides:
- Accurate multi-class classification across 5 threat categories
- Fast inference times suitable for real-time email screening
- Comprehensive confusion matrix analysis during training
- Detailed classification reports with precision, recall, and F1-scores

## Training Data

The system is trained on `phishing_data.csv` containing:
- Email content samples
- Corresponding threat classifications
- Diverse patterns representing all threat categories

## Future Enhancements

- 🔄 Real-time email gateway integration
- 📧 Outlook/Gmail plugin support
- 🌐 Multi-language support
- 📊 Advanced analytics dashboard
- 🔐 Authentication system for organization deployment
- 🤖 Continuous learning with user feedback
- ⚡ Performance optimization for high-volume processing

## Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for bugs and feature requests.

## License

This project is licensed under the MIT License - see LICENSE file for details.

## Disclaimer

CyDetect is designed to assist in email security but should not be the sole security measure. Always exercise caution with suspicious emails and implement additional security measures in production environments.

## Contact & Support

For questions, feedback, or support, please open an issue in the GitHub repository.

---

**Made with ❤️ for email security**
