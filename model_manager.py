"""
Model Management UI Component
Handles adding, removing, and managing custom models from the UI
"""

import streamlit as st
from typing import Dict, List
from model_registry import ModelRegistry

class ModelManager:
    def __init__(self, registry: ModelRegistry):
        self.registry = registry
    
    def render_model_registration_form(self):
        """Render form for registering new models"""
        st.subheader("🔧 Register Custom Model")
        
        with st.form("register_model_form"):
            col1, col2 = st.columns(2)
            
            with col1:
                provider = st.selectbox(
                    "Provider",
                    ["openai", "anthropic", "groq", "google", "custom"],
                    help="Select the AI provider"
                )
                
                model_name = st.text_input(
                    "Model Name",
                    placeholder="e.g., gpt-4-turbo, claude-3-opus",
                    help="Enter the exact model name from the provider"
                )
            
            with col2:
                endpoint = st.text_input(
                    "Endpoint (Optional)",
                    placeholder="Custom endpoint URL",
                    help="Leave empty for default provider endpoints"
                )
                
                max_tokens = st.number_input(
                    "Max Tokens",
                    min_value=100,
                    max_value=10000,
                    value=1000,
                    step=100,
                    help="Maximum tokens for responses"
                )
            
            description = st.text_area(
                "Description (Optional)",
                placeholder="Describe this model's capabilities",
                height=80
            )
            
            submitted = st.form_submit_button("🚀 Register Model", type="primary")
            
            if submitted:
                if provider and model_name:
                    success = self.registry.register_custom_model(
                        provider=provider,
                        model_name=model_name,
                        endpoint=endpoint if endpoint else None,
                        max_tokens=max_tokens
                    )
                    
                    if success:
                        st.success(f"✅ Model '{model_name}' registered successfully!")
                        st.rerun()
                    else:
                        st.error("❌ Failed to register model")
                else:
                    st.error("Please fill in Provider and Model Name")
    
    def render_registered_models(self):
        """Show all registered models"""
        st.subheader("📋 Registered Models")
        
        # Built-in models
        available_models = self.registry.get_available_models()
        api_status = self.registry.validate_api_keys()
        
        st.write("**Built-in Models:**")
        for provider, models in available_models.items():
            status_emoji = "✅" if api_status.get(provider, False) else "❌"
            with st.expander(f"{status_emoji} {provider.upper()} ({len(models)} models)"):
                for model in models:
                    st.write(f"• {model}")
        
        # Custom models
        custom_models = self.registry.get_custom_models()
        if custom_models:
            st.write("**Custom Models:**")
            for provider, models in custom_models.items():
                with st.expander(f"🔧 {provider.upper()} - Custom ({len(models)} models)"):
                    for model in models:
                        col1, col2 = st.columns([3, 1])
                        with col1:
                            st.write(f"• {model}")
                        with col2:
                            if st.button("🗑️", key=f"remove_{provider}_{model}", help="Remove model"):
                                if self.registry.remove_custom_model(provider, model):
                                    st.success(f"Removed {model}")
                                    st.rerun()
                                else:
                                    st.error("Failed to remove model")
        else:
            st.info("No custom models registered yet")
    
    def render_provider_info(self):
        """Show information about different providers"""
        st.subheader("🔍 Provider Information")
        
        provider_info = {
            "openai": {
                "name": "OpenAI",
                "models": ["gpt-4o", "gpt-4o-mini", "gpt-4-turbo", "gpt-3.5-turbo"],
                "docs": "https://platform.openai.com/docs/models",
                "api_key": "OPENAI_API_KEY"
            },
            "anthropic": {
                "name": "Anthropic",
                "models": ["claude-3-opus", "claude-3-sonnet", "claude-3-haiku"],
                "docs": "https://docs.anthropic.com/claude/docs/models-overview",
                "api_key": "ANTHROPIC_API_KEY"
            },
            "groq": {
                "name": "Groq",
                "models": ["llama3-70b-8192", "llama3-8b-8192", "mixtral-8x7b-32768"],
                "docs": "https://console.groq.com/docs/models",
                "api_key": "GROQ_API_KEY"
            },
            "google": {
                "name": "Google AI",
                "models": ["gemini-pro", "gemini-pro-vision"],
                "docs": "https://ai.google.dev/models/gemini",
                "api_key": "GOOGLE_API_KEY"
            }
        }
        
        for provider_key, info in provider_info.items():
            with st.expander(f"📖 {info['name']} Models"):
                st.write(f"**Available Models:** {', '.join(info['models'])}")
                st.write(f"**Required API Key:** `{info['api_key']}`")
                st.write(f"**Documentation:** [View Models]({info['docs']})")
