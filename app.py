"""
Burmese Language Model Benchmarking Tool
Main Streamlit application for testing and comparing AI models on Burmese language tasks
"""

import streamlit as st
import asyncio
import os
from dotenv import load_dotenv
from model_registry import ModelRegistry
from benchmark_engine import BenchmarkEngine
from visualizer import Visualizer
from test_manager import TestCaseManager
from model_manager import ModelManager
from test_cases import burmese_test_cases

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Burmese AI Model Benchmark",
    page_icon="🇲🇲",
    layout="wide"
)

def main():
    st.title("🇲🇲 Burmese Language Model Benchmarking Tool")
    st.markdown("Compare AI models on Burmese language understanding and generation tasks")
    
    # Initialize components
    if 'registry' not in st.session_state:
        st.session_state.registry = ModelRegistry()
    if 'benchmark_engine' not in st.session_state:
        st.session_state.benchmark_engine = BenchmarkEngine()
    if 'test_manager' not in st.session_state:
        st.session_state.test_manager = TestCaseManager()
    if 'model_manager' not in st.session_state:
        st.session_state.model_manager = ModelManager(st.session_state.registry)
    
    # Sidebar for configuration
    st.sidebar.header("Configuration")
    
    # API Key status
    st.sidebar.subheader("API Keys Status")
    api_status = st.session_state.registry.validate_api_keys()
    for provider, status in api_status.items():
        emoji = "✅" if status else "❌"
        st.sidebar.write(f"{emoji} {provider.upper()}")
    
    if not any(api_status.values()):
        st.sidebar.error("No API keys configured! Please check your .env file.")
        st.sidebar.info("Copy .env.example to .env and add your API keys:")
        st.sidebar.code("""
        OPENAI_API_KEY=your_openai_api_key_here
        ANTHROPIC_API_KEY=your_anthropic_api_key_here
        GROQ_API_KEY=your_groq_api_key_here
        GOOGLE_API_KEY=your_google_api_key_here
        """)
    
    # Model selection
    st.sidebar.subheader("Select Models")
    
    # Refresh models button
    if st.sidebar.button("🔄 Refresh Models", help="Reload models after adding custom ones"):
        st.session_state.registry = ModelRegistry()  # Reload config
        st.session_state.model_manager = ModelManager(st.session_state.registry)
        st.rerun()
    
    available_models = st.session_state.registry.get_available_models()
    selected_models = []
    
    for provider, models in available_models.items():
        if api_status.get(provider, False):
            st.sidebar.write(f"**{provider.upper()}**")
            for model in models:
                # Check if it's a custom model
                custom_models = st.session_state.registry.get_custom_models()
                is_custom = provider in custom_models and model in custom_models[provider]
                model_display = f"{model} {'🔧' if is_custom else ''}"
                
                if st.sidebar.checkbox(model_display, key=f"{provider}_{model}"):
                    selected_models.append((provider, model))
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🧪 Run Benchmark", "📊 Results", "🔧 Manage Models", "➕ Add Tests", "📋 Test Cases"])
    
    with tab1:
        st.header("Run Benchmark")
        
        if selected_models:
            st.write("Selected models:")
            for provider, model in selected_models:
                st.write(f"- {provider}/{model}")
            
            if st.button("🚀 Start Benchmark", type="primary"):
                with st.spinner("Running benchmark..."):
                    # Run benchmark asynchronously
                    loop = asyncio.new_event_loop()
                    asyncio.set_event_loop(loop)
                    
                    try:
                        results_df = loop.run_until_complete(
                            st.session_state.benchmark_engine.run_benchmark(selected_models)
                        )
                        st.session_state.results_df = results_df
                        st.success("Benchmark completed!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Benchmark failed: {e}")
                    finally:
                        loop.close()
        else:
            st.warning("Please select at least one model to benchmark")
    
    with tab2:
        st.header("Benchmark Results")
        
        if 'results_df' in st.session_state and not st.session_state.results_df.empty:
            visualizer = Visualizer()
            
            # Display visualizations
            col1, col2 = st.columns(2)
            with col1:
                visualizer.plot_accuracy_comparison(st.session_state.results_df)
            with col2:
                visualizer.plot_response_time(st.session_state.results_df)
            
            visualizer.plot_category_performance(st.session_state.results_df)
            visualizer.create_results_table(st.session_state.results_df)
        else:
            st.info("No results to display. Run a benchmark first!")
    
    with tab3:
        st.header("Manage Models")
        
        # Model registration form
        st.session_state.model_manager.render_model_registration_form()
        
        st.divider()
        
        # Show registered models
        col1, col2 = st.columns([2, 1])
        with col1:
            st.session_state.model_manager.render_registered_models()
        with col2:
            st.session_state.model_manager.render_provider_info()
    
    with tab4:
        st.header("Add Custom Test Cases")
        st.session_state.test_manager.render_test_form()
    
    with tab5:
        st.header("Test Cases")
        
        # Built-in test cases
        st.subheader("Built-in Test Cases")
        for test in burmese_test_cases:
            with st.expander(f"{test['id']} - {test['category']}"):
                st.write(f"**Input:** {test['input']}")
                st.write(f"**Expected:** {test['expected']}")
                st.write(f"**Description:** {test['description']}")
                st.write(f"**Difficulty:** {test['difficulty']}")
        
        # Custom test cases
        st.session_state.test_manager.show_existing_tests()

if __name__ == "__main__":
    main()
