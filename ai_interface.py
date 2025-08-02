"""
AI Model Interface for handling different providers
"""

import asyncio
import json
from typing import Dict, Any, Optional
from model_registry import ModelRegistry

class AIModelInterface:
    def __init__(self):
        self.registry = ModelRegistry()
    
    async def query_openai(self, model_name: str, prompt: str) -> str:
        """Query OpenAI models"""
        try:
            response = self.registry.openai_client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000,
                temperature=0.1
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def query_anthropic(self, model_name: str, prompt: str) -> str:
        """Query Anthropic models"""
        try:
            response = self.registry.anthropic_client.messages.create(
                model=model_name,
                max_tokens=1000,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def query_groq(self, model_name: str, prompt: str) -> str:
        """Query Groq models"""
        try:
            response = self.registry.groq_client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000,
                temperature=0.1
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def query_google(self, model_name: str, prompt: str) -> str:
        """Query Google models"""
        try:
            import google.generativeai as genai
            model = genai.GenerativeModel(model_name)
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error: {str(e)}"
    
    async def query_model(self, provider: str, model_name: str, prompt: str) -> str:
        """Universal model query interface"""
        query_methods = {
            'openai': self.query_openai,
            'anthropic': self.query_anthropic,
            'groq': self.query_groq,
            'google': self.query_google
        }
        
        if provider in query_methods:
            return await query_methods[provider](model_name, prompt)
        else:
            return f"Provider {provider} not supported"
