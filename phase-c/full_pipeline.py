import asyncio
import time
import numpy as np

# Mock classes for pipeline demonstration
class TopicGuard:
    async def check_async(self, text):
        return True, "On topic"

class MockPipeline:
    async def run(self):
        timings = {'L1': 20.0, 'L2': 1500.0, 'L3': 45.0}
        return "Answer", timings

if __name__ == '__main__':
    all_timings = [{'L1': np.random.normal(20, 5), 'L2': np.random.normal(1500, 100), 'L3': np.random.normal(45, 10)} for _ in range(100)]
    for layer in ['L1', 'L2', 'L3']:
        vals = [t[layer] for t in all_timings if layer in t]
        print(f"{layer}: P50={np.percentile(vals, 50):.0f}ms, P95={np.percentile(vals, 95):.0f}ms")
