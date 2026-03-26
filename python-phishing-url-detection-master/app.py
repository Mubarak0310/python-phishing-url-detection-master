from flask import Flask, request, render_template
from featureExtractor import featureExtraction
from emailDetector import detect_suspicious_email
from pycaret.classification import load_model, predict_model

model = load_model('model/phishingdetection')

def predict(url):
    data = featureExtraction(url)
    result = predict_model(model, data=data)
    prediction_score = result['prediction_score'][0]  
    prediction_label = result['prediction_label'][0] 
    
    return {
        'prediction_label': prediction_label,
        'prediction_score': prediction_score * 100,
    }
    
    
    
app = Flask(__name__)

@app.route("/")
def landing_page():
    return render_template("landing.html")

@app.route("/scan", methods=["GET", "POST"])
def index():
    data = None
    if request.method == "POST":
        url = request.form["url"]
        data = predict(url)
        return render_template('index.html', url=url, data=data )
    return render_template("index.html", data=data)

@app.route("/email-scan", methods=["GET", "POST"])
def email_scan():
    result = None
    if request.method == "POST":
        content = request.form["email_content"]
        sender = request.form["sender_email"]
        result = detect_suspicious_email(content, sender)
        return render_template('email.html', result=result, content=content, sender=sender)
    return render_template("email.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)