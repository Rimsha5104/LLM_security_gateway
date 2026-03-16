from presidio_analyzer import AnalyzerEngine
from presidio_analyzer import PatternRecognizer, Pattern

# Create analyzer
analyzer = AnalyzerEngine()


# 1. API KEY RECOGNIZER

api_pattern = Pattern(
    name="api_key",
    regex="sk-[A-Za-z0-9]{10,}",
    score=0.8
)
api_recognizer = PatternRecognizer(
    supported_entity="API_KEY",
    patterns=[api_pattern]
)
analyzer.registry.add_recognizer(api_recognizer)


# 2. STUDENT ID RECOGNIZER

student_pattern = Pattern(
    name="student_id",
    regex="STU-[0-9]{4}-[0-9]{3,5}",
    score=0.85
)
student_recognizer = PatternRecognizer(
    supported_entity="STUDENT_ID",
    patterns=[student_pattern]
)
analyzer.registry.add_recognizer(student_recognizer)


# 3. EMPLOYEE ID RECOGNIZER

employee_pattern = Pattern(
    name="employee_id",
    regex="EMP-[0-9]{5}",
    score=0.85
)
employee_recognizer = PatternRecognizer(
    supported_entity="EMPLOYEE_ID",
    patterns=[employee_pattern]
)
analyzer.registry.add_recognizer(employee_recognizer)


# Function to detect PII

def detect_pii(text):
    results = analyzer.analyze(
        text=text,
        language="en"
    )
    return results