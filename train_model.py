import pandas as pd
import numpy as np
import os
import re
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download NLTK data
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

def preprocess_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    stop_words = set(stopwords.words('english'))
    lemmatizer = WordNetLemmatizer()
    words = text.split()
    words = [lemmatizer.lemmatize(w) for w in words if w not in stop_words]
    return " ".join(words)

def extract_features(text):
    if not isinstance(text, str):
        return [0] * 6
    
    # Feature 1: URL Count
    url_count = len(re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', text))
    
    # Feature 2: Phishing Keywords
    phish_keywords = ["urgent", "verify", "account", "suspend", "login", "password"]
    phish_count = sum(1 for word in phish_keywords if word in text.lower())
    
    # Feature 3: Malware Markers (Attachments/Executables)
    malware_keywords = [".zip", ".exe", ".scr", ".js", "attachment", "download", "installed"]
    malware_count = sum(1 for word in malware_keywords if word in text.lower())
    
    # Feature 4: BEC Markers (Financial/Impersonation)
    bec_keywords = ["wire transfer", "confidential", "ceo", "president", "urgent pay", "bank transfer", "swift code"]
    bec_count = sum(1 for word in bec_keywords if word in text.lower())
    
    # Feature 5: Spam Markers (Prizes/Marketing)
    spam_keywords = ["winner", "congratulations", "free", "claim", "gift card", "unlimited", "90% off"]
    spam_count = sum(1 for word in spam_keywords if word in text.lower())
    
    # Feature 6: Special character density
    special_char_count = len(re.findall(r'[@#$%^&*!]', text))
    
    return [url_count, phish_count, malware_count, bec_count, spam_count, special_char_count]

def generate_synthetic_data(n=3000):
    print("Generating multi-threat synthetic dataset...")
    
    categories = {
        0: { # Safe
            "name": "Safe",
            "templates": [
                "Hi Team, meeting agenda attached for tomorrow.",
                "Your Amazon order has been shipped.",
                "RE: Project update. Let's discuss on Monday.",
                "Invitation to the company picnic this Friday.",
                "Weekly report is available on the internal portal."
            ]
        },
        1: { # Phishing
            "name": "Phishing",
            "templates": [
                "Urgent: Your account is suspended. Login to verify: http://secure-login.net",
                "Phishing attempt detected. Click here to secure your profile.",
                "Action Required: Verify your Apple ID at http://id-support.com",
                "Your password will expire soon. Update it at our portal: http://get-new-pass.com",
                "Bank of America Security Alert: Unusual login detected. Visit http://boa-secure.com"
            ]
        },
        2: { # Malware
            "name": "Malware",
            "templates": [
                "Please find the attached invoice.zip for your review.",
                "Important software update required. Download and run update.exe immediately.",
                "Your computer is unprotected. Download our security tool to remove viruses.",
                "Suspicious document detected in your drive. Open secure_doc.scr to view.",
                "Action Required: Install the new certificate from attachment.js to continue."
            ]
        },
        3: { # BEC
            "name": "BEC",
            "templates": [
                "CEO: Are you at your desk? I need an urgent wire transfer processed today.",
                "Confidential: This is a private matter. We need to initiate a SWIFT transfer to a new vendor.",
                "URGENT: Regarding the acquisition, please send the funds to the attached bank details.",
                "President: I'm in a meeting. Please process this payment immediately. Details inside.",
                "Accounting Dept: We've changed our bank account info. Use this new SWIFT code for transfers."
            ]
        },
        4: { # Spam
            "name": "Spam",
            "templates": [
                "Congratulations! You've been selected as our winner for a $500 Walmart Gift Card.",
                "Limited Time! Get 95% off on our latest smartwatch collection. Shop now!",
                "You have 3 unread messages from singles in your area. Click here to read.",
                "Win big tonight! Register at SuperCasino and get 100 free spins.",
                "Claim your $1000 prize now! No purchase necessary."
            ]
        }
    }
    
    data = []
    for _ in range(n):
        label = np.random.randint(0, 5)
        cat = categories[label]
        text = np.random.choice(cat["templates"]) + " " + " ".join(np.random.choice(cat["templates"], 1))
        data.append({"text": text, "label": label})
    
    return pd.DataFrame(data)

def main():
    df = generate_synthetic_data()

    print("Preprocessing text...")
    df['clean_text'] = df['text'].apply(preprocess_text)
    
    print("Extracting features...")
    features = np.array(df['text'].apply(extract_features).tolist())
    
    print("Vectorizing body text...")
    tfidf = TfidfVectorizer(max_features=2000)
    text_features = tfidf.fit_transform(df['clean_text']).toarray()
    
    # Combine features
    X = np.hstack((text_features, features))
    y = df['label']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Multi-Class RandomForest model...")
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = accuracy_score(y_test, y_pred := model.predict(X_test))
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy:.4f}")
    print(classification_report(y_test, y_pred))
    
    print("Saving model artifacts...")
    joblib.dump(model, 'classifier.joblib')
    joblib.dump(tfidf, 'vectorizer.joblib')
    
    stats = {
        'accuracy': accuracy,
        'confusion_matrix': cm.tolist(),
        'test_size': len(y_test),
        'labels': ["Safe", "Phishing", "Malware", "BEC", "Spam"]
    }
    joblib.dump(stats, 'model_stats.joblib')
    print("Multi-Threat Engine Updated.")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()
