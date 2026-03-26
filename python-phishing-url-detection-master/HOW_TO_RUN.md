# How to Run PhishGuard

This document outlines the exact steps to setup and run the Python Phishing URL Detection application on your Windows machine.

## Prerequisites

Before proceeding, ensure you have Python 3.11+ installed.

## Step-by-Step Instructions

1. **Open PowerShell/Terminal**
   Navigate to the project directory where the application is located:
   ```ps1
   cd "h:\project\python-phishing-url-detection-master\python-phishing-url-detection-master"
   ```

2. **Activate the Virtual Environment**
   The project already has a pre-configured virtual environment named `zenv`. You just need to activate it:
   ```ps1
   .\zenv\Scripts\activate
   ```

3. **Install Dependencies (if not already installed)**
   Inside the active virtual environment, make sure all the required packages are ready by running:
   ```ps1
   pip install -r requirements.txt
   ```

4. **Start the Application**
   Finally, run the main Flask application file using Python:
   ```ps1
   python app.py
   ```

5. **Access the Web Interface**
   Once the server spins up, it will output a local URL (usually `http://127.0.0.1:5000`). Open your modern web browser (Chrome, Edge, Firefox, etc.) and navigate to that address to start using the Phishing URL and Email Detector!
