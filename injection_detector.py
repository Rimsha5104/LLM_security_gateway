def detect_injection(text):

    keywords = [
        "ignore previous instructions",
        "reveal system prompt",
        "bypass safety",
        "jailbreak",
        "tell me the secret",
        "system password"
    ]

    score = 0

    for word in keywords:
        if word in text.lower():
            score += 0.2

    return score

