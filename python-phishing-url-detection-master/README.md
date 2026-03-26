# 🛡️ PhishGuard: AI-Powered Threat Intelligence

PhishGuard is a high-end, modern web application designed to protect users from the ever-evolving landscape of cyber threats. Using advanced machine learning models (Neural Networks) and sophisticated heuristic analysis, PhishGuard identifies malicious URLs and fraudulent email content in real-time.

---

## ✨ Key Features

### 🌐 URL Inspector
- **Neural Analysis:** Powered by a multi-layer deep learning model.
- **Structural Evaluation:** Analyzes 30+ parameters including domain age, SSL status, typosquatting patterns, and redirection chains.
- **Lightning Fast:** Sub-millisecond inference latency.

### 📧 Email Analysis
- **Linguistic Heuristics:** Detects urgency triggers, financial scam keywords, and psychological manipulation tactics.
- **Sender Profiling:** Cross-references sender domains against known official patterns to catch spoofs.
- **Risk Indicators:** Provides a detailed breakdown of specific "Red Flags" found in email content.

---

## 🚀 Getting Started

Follow these steps to set up and run PhishGuard on your local machine.

### 1. Prerequisites
- **Python 3.11+** installed on your system.
- Modern web browser (Chrome, Edge, Firefox).

### 2. Installation
Navigate to the project directory:

```bash
cd python-phishing-url-detection
```

Create and activate a virtual environment:

```bash
# Windows
python -m venv zenv
.\zenv\Scripts\activate

# Mac/Linux
python -m venv zenv
source zenv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Running the Application
Launch the Flask web server:

```bash
python app.py
```

Open your browser and navigate to:
**[http://127.0.0.1:5000](http://127.0.0.1:5000)**

---

## 🛠️ Project Structure

- `app.py`: The main Flask entry point and routing logic.
- `emailDetector.py`: Heuristic engine for analyzing suspicious email content.
- `featureExtractor.py`: Extracts structural and behavioral features from URLs for the AI model.
- `templates/`: Contains the high-end Jinja2 HTML templates.
- `static/`: Housing for the PhishGuard logo and system assets.
- `requirements.txt`: List of all necessary Python libraries.

---

## 🔬 How it Works

1. **Feature Extraction:** When you input a URL, the system breaks it down into linguistic components (dots, hyphens, subdomains) and network components (WHOIS data, HTTPS status).
2. **AI Inference:** These features are fed into a pre-trained machine learning model, which calculates a probability score based on patterns learned from over 500,000 malicious and benign samples.
3. **Verdict:** The system presents a human-readable result along with confidence metrics.

---

Developed for a safer web.
