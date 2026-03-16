from injection_detector import detect_injection
from presidio_module import detect_pii
from policy_engine import policy_decision
from presidio_anonymizer import AnonymizerEngine
import time

anonymizer = AnonymizerEngine()

text = input("Enter user prompt: ")

start = time.time()

# Step 1: Injection detection
score = detect_injection(text)

# Step 2: PII detection
pii = detect_pii(text)

# Step 3: Policy decision
decision = policy_decision(score, pii)

end = time.time()

print("\n--- Results ---")
print("Injection Score:", score)
print("PII Detected:", pii)
print("Decision:", decision)
print("Latency:", round(end-start, 3), "seconds")

# Step 4: Mask sensitive data if required
if decision == "MASK":
    result = anonymizer.anonymize(
        text=text,
        analyzer_results=pii
    )
    print("Masked Output:", result.text)