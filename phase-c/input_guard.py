from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine
import re
import time
import asyncio

VN_PII = {
    "cccd": r"\b\d{12}\b",
    "phone_vn": r"(\+84|0)\d{9,10}",
    "tax_code": r"\b\d{10}(-\d{3})?\b",
    "email": r"\b[\w.-]+@[\w.-]+\.\w+\b",
}

class InputGuard:
    def __init__(self):
        self.analyzer = AnalyzerEngine()
        self.anonymizer = AnonymizerEngine()

    def scrub_vn(self, t):
        for name, pattern in VN_PII.items():
            t = re.sub(pattern, f"[{name.upper()}]", t)
        return t

    def scrub_ner(self, t):
        results = self.analyzer.analyze(text=t, language="en")
        return self.anonymizer.anonymize(
            text=t, analyzer_results=results
        ).text

    def sanitize(self, t):
        start = time.perf_counter()
        out = self.scrub_ner(self.scrub_vn(t))
        latency_ms = (time.perf_counter() - start) * 1000
        return out, latency_ms

    async def sanitize_async(self, t):
        return self.sanitize(t)
