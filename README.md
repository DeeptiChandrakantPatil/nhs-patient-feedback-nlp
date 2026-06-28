# 🏥 NHS Patient Feedback Triaging Engine (NLP Prototype)

## 📌 Project Overview
This project is an automated Natural Language Processing (NLP) prototype designed to ingest unstructured NHS patient feedback (such as Friends and Family Test data). It automatically redacts patient identifiers, classifies sentiment, and routes complaints to specific hospital operational teams.

## ⚙️ How It Works (The Core Architecture)
1. **Information Governance (IG) Filter**: A regex pipeline that scrubs Patient Identifiable Information (PII) like UK postcodes and 10-digit NHS numbers to simulate strict GDPR compliance.
2. **Sentiment Classification Engine**: Utilises `NLTK` (VADER Lexicon) to calculate text compound scores and flag systemic risks.
3. **Operational Routing Logic**: Text-matching rules map patient complaints directly to hospital departments (e.g., Estates & Facilities for hygiene issues, Waiting Times for delays).

## 📊 Sample Test Case Demonstrated
- **Input Text**: *"My postcode is L8 1AB. I spent 4 hours waiting on the dirty floor of the ward before a nurse saw me."*
- **Anonymised Output**: *"My postcode is [REDACTED POSTCODE]. I spent 4 hours waiting on the dirty floor of the ward before a nurse saw me."*
- **Sentiment Outcome**: `🚨 Complaint / Operational Risk Area`
- **Department Routing**: `📊 Waiting Times & Performance Team | 🛠️ Estates, Facilities & Infection Control`

## ⚖️ Clinical Governance & Audit Logging
To ensure clinical safety and human-in-the-loop oversight, the prototype includes a data logging mechanism via the 'Flag' component. This simulates an NHS clinical audit trail, allowing administrative staff to flag discrepancies in machine learning outputs (e.g., misclassified sentiment or missed PII) and write them instantly to a local audit log (`flagged/log.csv`) for subsequent dataset retraining.

## 🏃 Setup and Deployment
1. Ensure dependencies are installed: `pip install gradio nltk pandas`
2. Run the deployment file: `python app.py`
3. Access the interactive UI locally at `http://127.0.0.1:7860`
