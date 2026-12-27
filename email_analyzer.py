import re

URGENT_WORDS = ["immediately", "account suspended", "urgent", "act now", "will be closed"]
CREDENTIAL_WORDS = ["password", "otp", "bank details", "pin", "credit card"]
SHORTENED_DOMAINS = ["bit.ly", "tinyurl.com", "t.co", "goo.gl"]
FAKE_BRANDS = ["paypa1", "micros0ft", "g00gle", "amaz0n", "app1e"]

def analyze(subject, body):
    text = (subject + " " + body).lower()
    score = 0
    reasons = []

    for word in URGENT_WORDS:
        if word in text:
            score += 2
            reasons.append(f"Urgent language: '{word}'")
            break

    for word in CREDENTIAL_WORDS:
        if word in text:
            score += 3
            reasons.append(f"Requests sensitive information: '{word}'")
            break

    if "attachment" in text or ".zip" in text or ".exe" in text:
        score += 2
        reasons.append("Mentions an attachment")

    links = re.findall(r"https?://[^\s]+", body)
    for link in links:
        score += 1
        reasons.append(f"Contains a link: {link}")

        domain = re.sub(r"https?://", "", link).split("/")[0].lower()
        if domain in SHORTENED_DOMAINS:
            score += 3
            reasons.append("Uses a shortened link")

        if re.search(r"https?://\d+\.\d+\.\d+\.\d+", link):
            score += 3
            reasons.append("Link uses a raw IP address")

        if any(brand in link.lower() for brand in FAKE_BRANDS):
            score += 3
            reasons.append("Domain imitates a known brand")

    if score >= 6:
        label = "High"
    elif score >= 3:
        label = "Medium"
    else:
        label = "Low"

    return score, label, reasons

def main():
    with open("sample_emails.txt", encoding="utf-8") as f:
        content = f.read()

    emails = [e.strip() for e in content.split("===") if e.strip()]

    for i, email in enumerate(emails, 1):
        expected = re.search(r"Expected:\s*(.+)", email).group(1)
        subject = re.search(r"Subject:\s*(.+)", email).group(1)
        body = re.search(r"Body:\s*(.+)", email, re.S).group(1).strip()

        score, label, reasons = analyze(subject, body)

        print(f"\nEmail {i}: {subject}")
        print(f"Expected: {expected} | Score: {score} | Risk: {label}")
        print("Reasons:", "; ".join(reasons) if reasons else "None")

if __name__ == "__main__":
    main()