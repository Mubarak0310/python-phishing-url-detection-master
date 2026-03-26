# Test Data for Phishing URL Detection

This file contains a list of legitimate and potentially malicious (phishing) URLs designed to test the URL detection model. 

## 🟢 Legitimate URLs (Real)
These are standard, safe URLs from well-known domains. The model should classify these as safe (`0 = False`).

1. `https://www.google.com/`
2. `https://github.com/`
3. `https://www.microsoft.com/en-us/`
4. `https://www.apple.com/`
5. `https://www.amazon.com/`

---

## 🔴 Phishing URLs (Fake/Test)
These URLs have been crafted to mimic common phishing patterns (like IP addresses, hyphens in the domain, sensitive keywords, and URL shorteners) to trigger the detection features. The model should classify these as phishing (`1 = True`).

1. `http://secure-login.paypal.account-update.com/` (Contains hyphens and sensitive words)
2. `http://192.168.1.100/admin/login.php` (Raw IP Address instead of a domain name)
3. `http://support.microsoft-security-update.com/` (Typosquatting with hyphens)
4. `http://bit.ly/3x8A92` (Uses URL shortening service)
5. `http://www.netflix.com-login.admin.user-auth.tv/` (Deceptive domain structure) 

---
**How to use:**
You can copy these URLs and paste them into the running web interface (`http://127.0.0.1:5000`) or pass them to the `predict()` function in `main.py` to see the model's predictions.
