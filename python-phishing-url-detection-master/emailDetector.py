import re

def detect_suspicious_email(email_content, sender_email=""):
    score = 0
    reasons = []

    # 1. Check for suspicious keywords in content
    suspicious_keywords = [
        r"urgent", r"action required", r"account suspended", r"verify your account",
        r"lottery", r"winner", r"unusual activity", r"security alert", r"password reset",
        r"bank", r"payment", r"invoice", r"delivery failed", r"click here"
    ]
    
    keyword_count = 0
    for kw in suspicious_keywords:
        if re.search(kw, email_content, re.IGNORECASE):
            keyword_count += 1
    
    if keyword_count > 0:
        score += keyword_count * 15
        reasons.append(f"Found {keyword_count} suspicious keywords.")

    # 2. Check for suspicious sender email patterns
    if sender_email:
        # Check for numeric strings in username
        if re.search(r"\d{5,}", sender_email):
            score += 20
            reasons.append("Sender email contains a suspicious long numeric string.")
        
        # Check for common free email providers if content is "official"
        official_keywords = ["bank", "paypal", "microsoft", "google", "amazon", "netflix"]
        is_official_content = any(re.search(kw, email_content, re.IGNORECASE) for kw in official_keywords)
        
        free_providers = ["gmail.com", "outlook.com", "yahoo.com", "hotmail.com"]
        sender_domain = sender_email.split('@')[-1] if '@' in sender_email else ""
        
        if is_official_content and sender_domain in free_providers:
            score += 40
            reasons.append("Official-looking content sent from a free email provider.")

    # 3. Check for suspicious links (simplified)
    links = re.findall(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', email_content)
    if len(links) > 2:
        score += 20
        reasons.append("Multiple links found in content.")

    # Final Classification
    is_suspicious = score >= 50
    confidence = min(score, 100)

    return {
        "is_suspicious": is_suspicious,
        "score": confidence,
        "reasons": reasons
    }
