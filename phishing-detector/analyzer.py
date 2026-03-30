from utils import has_ip_address, count_dots, is_https
import config

def analyze_url(url):
    score = 0
    reasons = []

    # HTTPS check
    if not is_https(url):
        score += 1
        reasons.append("Not using HTTPS")

    # Length check
    if len(url) > 75:
        score += 1
        reasons.append("URL too long")

    # Keywords check
    for word in config.SUSPICIOUS_WORDS:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious keyword: {word}")
            break

    # Subdomain check
    if count_dots(url) > 3:
        score += 1
        reasons.append("Too many subdomains")

    # IP address check
    if has_ip_address(url):
        score += 2
        reasons.append("IP address used instead of domain")

    # Final classification
    if score <= config.SAFE_THRESHOLD:
        result = "Safe"
    elif score <= config.SUSPICIOUS_THRESHOLD:
        result = "Suspicious"
    else:
        result = "Phishing "

    return result, reasons, score