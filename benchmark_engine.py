"""
Benchmarking Engine for Burmese Language Models
Runs tests and calculates scores
"""

import asyncio
import time
from typing import List, Dict, Any
from test_cases import burmese_test_cases, custom_test_cases
from ai_interface import AIModelInterface
import pandas as pd

class BenchmarkEngine:
    def __init__(self):
        self.ai_interface = AIModelInterface()
        self.results = []
    
    def calculate_similarity(self, expected: str, actual: str) -> float:
        """Calculate similarity between expected and actual output"""
        # Simple similarity calculation - can be improved with more sophisticated methods
        expected_clean = expected.lower().strip()
        actual_clean = actual.lower().strip()
        
        if expected_clean == actual_clean:
            return 1.0
        elif expected_clean in actual_clean or actual_clean in expected_clean:
            return 0.7
        else:
            # Check for keyword matches
            expected_words = set(expected_clean.split())
            actual_words = set(actual_clean.split())
            if expected_words & actual_words:
                return len(expected_words & actual_words) / len(expected_words)
            return 0.0
    
    async def run_single_test(self, test_case: Dict, provider: str, model_name: str) -> Dict[str, Any]:
        """Run a single test case"""
        start_time = time.time()
        
        response = await self.ai_interface.query_model(
            provider, 
            model_name, 
            test_case['input']
        )
        
        end_time = time.time()
        response_time = end_time - start_time
        
        accuracy = self.calculate_similarity(test_case['expected'], response)
        
        return {
            'test_id': test_case['id'],
            'category': test_case['category'],
            'provider': provider,
            'model': model_name,
            'input': test_case['input'],
            'expected': test_case['expected'],
            'actual': response,
            'accuracy': accuracy,
            'response_time': response_time,
            'difficulty': test_case['difficulty']
        }
    
    async def run_benchmark(self, selected_models: List[tuple], test_cases: List[Dict] = None) -> pd.DataFrame:
        """Run benchmark for selected models"""
        if test_cases is None:
            test_cases = burmese_test_cases + custom_test_cases
        
        tasks = []
        for provider, model_name in selected_models:
            for test_case in test_cases:
                tasks.append(self.run_single_test(test_case, provider, model_name))
        
        # Run tests concurrently
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Filter out exceptions and store results
        valid_results = [r for r in results if not isinstance(r, Exception)]
        self.results.extend(valid_results)
        
        return pd.DataFrame(valid_results)
