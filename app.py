from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

app = Flask(__name__)

# Load Model Artifacts
model = joblib.load('classifier.joblib')
tfidf = joblib.load('vectorizer.joblib')
stats = joblib.load('model_stats.joblib')

# NLTK setup
stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

THREAT_METADATA = {
    "Safe": {"severity": "Low", "action": "No action required.", "color": "#39ff14"},
    "Phishing": {"severity": "High", "action": "Do not click any links. Report as phishing.", "color": "#00f2ff"},
    "Malware": {"severity": "Critical", "action": "Do not open attachments. Delete immediately.", "color": "#bc13fe"},
    "BEC": {"severity": "Critical", "action": "Verify via secondary channel (phone). Notify IT.", "color": "#ff003c"},
    "Spam": {"severity": "Medium", "action": "Unsubscribe or block the sender.", "color": "#ff8c00"}
}

def preprocess_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

def extract_features(text):
    if not isinstance(text, str):
        return [0] * 6
    
    url_count = len(re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text))
    
    phish_keywords = ["urgent", "verify", "account", "suspend", "login", "password"]
    phish_count = sum(1 for word in phish_keywords if word in text.lower())
    
    malware_keywords = [".zip", ".exe", ".scr", ".js", "attachment", "download", "installed"]
    malware_count = sum(1 for word in malware_keywords if word in text.lower())
    
    bec_keywords = ["wire transfer", "confidential", "ceo", "president", "urgent pay", "bank transfer", "swift code"]
    bec_count = sum(1 for word in bec_keywords if word in text.lower())
    
    spam_keywords = ["winner", "congratulations", "free", "claim", "gift card", "unlimited", "90% off"]
    spam_count = sum(1 for word in spam_keywords if word in text.lower())
    
    special_char_count = len(re.findall(r'[@#$%^&*!]', text))
    
    return [url_count, phish_count, malware_count, bec_count, spam_count, special_char_count]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    email_content = data.get('content', '')
    
    if not email_content:
        return jsonify({'error': 'No content provided'}), 400
        
    clean_text = preprocess_text(email_content)
    manual_features = np.array(extract_features(email_content)).reshape(1, -1)
    text_vector = tfidf.transform([clean_text]).toarray()
    
    X = np.hstack((text_vector, manual_features))
    
    prediction_idx = model.predict(X)[0]
    probabilities = model.predict_proba(X)[0]
    
    threat_type = stats['labels'][prediction_idx]
    metadata = THREAT_METADATA.get(threat_type, THREAT_METADATA["Safe"])
    confidence = float(probabilities[prediction_idx]) * 100
    
    return jsonify({
        'result': threat_type,
        'confidence': f"{confidence:.2f}%",
        'severity': metadata['severity'],
        'recommended_action': metadata['action'],
        'color': metadata['color'],
        'is_phishing': bool(threat_type != "Safe"),
        'features': {
            'urls': int(manual_features[0][0]),
            'phish_tags': int(manual_features[0][1]),
            'malware_tags': int(manual_features[0][2]),
            'bec_tags': int(manual_features[0][3]),
            'spam_tags': int(manual_features[0][4]),
            'special_chars': int(manual_features[0][5])
        }
    })

@app.route('/stats')
def get_stats():
    return jsonify(stats)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
