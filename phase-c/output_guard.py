import requests
import time
import asyncio

class OutputGuardAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://api.groq.com/openai/v1/chat/completions"

    def check(self, user_input, agent_response):
        # Mocking check for lab
        start = time.perf_counter()
        time.sleep(0.04) # simulate latency
        latency_ms = (time.perf_counter() - start) * 1000
        is_safe = "safe" in agent_response.lower()
        return is_safe, agent_response, latency_ms

    async def check_async(self, user_input, agent_response):
        return self.check(user_input, agent_response)
