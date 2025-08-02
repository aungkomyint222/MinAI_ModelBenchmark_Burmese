"""
Model Registry for AI Model Management
Handles registration and loading of different AI models
"""

import openai
import anthropic
import google.generativeai as genai
from groq import Groq
import os
from typing import Dict, Any
import yaml
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class ModelRegistry:
    def __init__(self, config_path: str = "config.yaml"):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        self.models = {}
        self._initialize_clients()
    
    def _initialize_clients(self):
        """Initialize API clients with environment variables"""
        try:
            if os.getenv('OPENAI_API_KEY'):
                self.openai_client = openai.OpenAI()
            if os.getenv('ANTHROPIC_API_KEY'):
                self.anthropic_client = anthropic.Anthropic()
            if os.getenv('GROQ_API_KEY'):
                self.groq_client = Groq()
            if os.getenv('GOOGLE_API_KEY'):
                genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))
        except Exception as e:
            print(f"Warning: Could not initialize some API clients: {e}")
    
    def register_model(self, provider: str, model_name: str, model_config: Dict[str, Any]):
        """Register a model in the registry"""
        if provider not in self.models:
            self.models[provider] = {}
        self.models[provider][model_name] = model_config
        return f"{provider}/{model_name}"
    
    def register_custom_model(self, provider: str, model_name: str, endpoint: str = None, max_tokens: int = 1000) -> bool:
        """Register a custom model from UI"""
        try:
            model_config = {
                "endpoint": endpoint or "default",
                "max_tokens": max_tokens
            }
            
            # Add to config
            if provider not in self.config['models']:
                self.config['models'][provider] = {}
            self.config['models'][provider][model_name] = model_config
            
            # Save to file
            self._save_config()
            return True
        except Exception as e:
            print(f"Error registering model: {e}")
            return False
    
    def remove_custom_model(self, provider: str, model_name: str) -> bool:
        """Remove a custom model"""
        try:
            if provider in self.config['models'] and model_name in self.config['models'][provider]:
                del self.config['models'][provider][model_name]
                self._save_config()
                return True
            return False
        except Exception as e:
            print(f"Error removing model: {e}")
            return False
    
    def _save_config(self):
        """Save current config to file"""
        try:
            with open("config.yaml", 'w', encoding='utf-8') as f:
                yaml.dump(self.config, f, default_flow_style=False, allow_unicode=True)
        except Exception as e:
            print(f"Error saving config: {e}")
    
    def get_custom_models(self) -> Dict[str, list]:
        """Get only custom models (not built-in ones)"""
        built_in_models = {
            'openai': ['gpt-4o-mini', 'gpt-4o'],
            'anthropic': ['claude-3-haiku', 'claude-3-sonnet'],
            'groq': ['llama3-8b-8192', 'mixtral-8x7b-32768'],
            'google': ['gemini-pro']
        }
        
        custom = {}
        for provider, models in self.config['models'].items():
            custom_models = []
            for model_name in models.keys():
                if provider not in built_in_models or model_name not in built_in_models[provider]:
                    custom_models.append(model_name)
            if custom_models:
                custom[provider] = custom_models
        return custom
    
    def get_available_models(self) -> Dict[str, list]:
        """Get list of all available models by provider"""
        available = {}
        for provider, models in self.config['models'].items():
            available[provider] = list(models.keys())
        return available
    
    def validate_api_keys(self) -> Dict[str, bool]:
        """Check which API keys are available"""
        return {
            'openai': bool(os.getenv('OPENAI_API_KEY')),
            'anthropic': bool(os.getenv('ANTHROPIC_API_KEY')),
            'groq': bool(os.getenv('GROQ_API_KEY')),
            'google': bool(os.getenv('GOOGLE_API_KEY'))
        }
