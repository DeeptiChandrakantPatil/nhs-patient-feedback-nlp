import gradio as gr
import pandas as pd
import re
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# CRUCIAL: Download the required lexicon model automatically on startup
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

# Initialize the analyzer
sia = SentimentIntensityAnalyzer()

def redact_nhs_pii(text):
    """Simulates NHS Information Governance by redacting PII."""
    # Redact 10-digit NHS Numbers (e.g., 485 777 3456 or 4857773456)
    text = re.sub(r'\b\d{3}\s?\d{3}\s?\d{4}\b|\b\d{10}\b', '[REDACTED NHS NUMBER]', text)
    # Redact UK Postcodes
    text = re.sub(r'\b[A-Z]{1,2}\d[A-Z\d]?\s?\d[A-Z]{2}\b', '[REDACTED POSTCODE]', text, flags=re.IGNORECASE)
    return text

def analyze_nhs_text(patient_review):
    if not patient_review.strip():
        return "Please enter valid feedback.", "N/A", "N/A"
    
    # 1. Apply Information Governance Check (Anonymization)
    clean_text = redact_nhs_pii(patient_review)
    
    # 2. Run Sentiment Analysis
    score = sia.polarity_scores(clean_text)['compound']
    
    # 3. Categorize based on NHS Clinical/Operational Metrics
    if score >= 0.05:
        category = "🌟 Compliment (Positive Experience)"
    elif score <= -0.05:
        category = "🚨 Complaint / Operational Risk Area"
    else:
        category = "😐 Neutral Feedback"
        
    # 4. Keyword Routing Logic for Hospital Teams
    routing = "General Administration & PALS"
    review_lower = clean_text.lower()
    
    if any(w in review_lower for w in ['wait', 'hours', 'delay', 'queue', 'cancelled', 'late']):
        routing = "📊 Waiting Times & Performance Team"
    elif any(w in review_lower for w in ['clean', 'dirty', 'food', 'ward', 'hygiene', 'bed']):
        routing = "🛠️ Estates, Facilities & Infection Control"
    elif any(w in review_lower for w in ['nurse', 'doctor', 'rude', 'dismissed', 'ignored', 'staff']):
        routing = "👩‍⚕️ Clinical Staff Governance & Quality"

    # Format the outputs nicely for the user interface
    sentiment_summary = f"Sentiment Score: {score:.2f} ({category})"
    
    return clean_text, sentiment_summary, routing

# Build the Medical Interface Layout
interface = gr.Interface(
    fn=analyze_nhs_text,
    inputs=gr.Textbox(
        lines=4, 
        placeholder="Type patient review here... (e.g., 'My NHS number is 1234567890. I waited 5 hours in A&E and the staff were rude.')"
    ),
    outputs=[
        gr.Textbox(label="1. Anonymised Text (Information Governance Layer)"),
        gr.Textbox(label="2. AI Sentiment Categorisation"),
        gr.Textbox(label="3. Suggested Internal Hospital Routing")
    ],
    title="🏥 NHS Patient Feedback Triaging Engine",
    description="An AI prototype designed for NHS Trusts to automatically scrub patient data of identifiers, classify unstructured text, and route issues to appropriate hospital departments.",
    theme="soft"
)

if __name__ == "__main__":
    # Launch local server
    interface.launch()
