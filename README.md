# Burmese Language Model Benchmarking Tool 🇲🇲

> **⚠️ Development Status: This project is currently under active development. Features and functionality may change as we continue to improve and expand the tool.**

A comprehensive Streamlit application for benchmarking AI models on Burmese language tasks including grammar, translation, sentiment analysis, cultural context understanding, and text comprehension.

## Features

- **Multi-Model Support**: Test OpenAI, Anthropic, Groq, and Google models
- **Custom Model Registration**: Add new models from any provider via UI
- **Comprehensive Test Categories**: Grammar, translation, sentiment, cultural context, comprehension
- **Custom Test Cases**: Add your own Burmese language test cases
- **Visual Analytics**: Compare model performance with interactive charts
- **Export Results**: Download benchmark results as CSV
- **Modular Architecture**: Each file under 100 lines of code

## Setup

### 1. Install Dependencies
The project uses a virtual environment for better dependency management:
```bash
# Dependencies are automatically installed when you configure the environment
# Core packages: streamlit, pandas, numpy, openai, anthropic, groq, google-generativeai, plotly
```

### 2. Set API Keys
Copy the example environment file and add your API keys:

**Windows:**
```powershell
copy .env.example .env
```

**Linux/Mac:**
```bash
cp .env.example .env
```

Then edit the `.env` file and add your actual API keys:
```
OPENAI_API_KEY=your_actual_openai_key
ANTHROPIC_API_KEY=your_actual_anthropic_key
GROQ_API_KEY=your_actual_groq_key
GOOGLE_API_KEY=your_actual_google_key
```

### 3. Run the Application

**Option 1: Using the start script (Recommended)**
```bash
# Windows Command Prompt
run.bat

# Windows PowerShell  
.\run.ps1
```

**Option 2: Manual start**
```bash
C:/Users/OS/Documents/GitHub/MinAI_ModelBenchmark_Burmese/.venv/Scripts/streamlit.exe run app.py
```

## File Structure

```
├── .env.example           # Environment variables template
├── .gitignore             # Git ignore file (includes .env)
├── run.bat                # Windows batch start script
├── run.ps1                # PowerShell start script
├── app.py                 # Main Streamlit application (113 lines)
├── model_registry.py       # Model management and registration (58 lines)
├── ai_interface.py         # AI model interface layer (67 lines)
├── benchmark_engine.py     # Benchmarking logic and scoring (71 lines)
├── visualizer.py          # Chart and visualization components (72 lines)
├── test_manager.py        # Custom test case management (96 lines)
├── test_cases.py          # Built-in Burmese test cases (45 lines)
├── config.yaml            # Configuration for models and scoring
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Usage

### 1. Configure API Keys
- Copy `.env.example` to `.env` and add your actual API keys
- Check the sidebar to see which API keys are configured
- At least one API key is required to run benchmarks

### 2. Select Models
- Choose models from available providers in the sidebar
- Multiple models can be selected for comparison

### 3. Run Benchmark
- Click "🚀 Start Benchmark" to test selected models
- Results are automatically saved and displayed

### 4. View Results
- See accuracy comparisons, response times, and category performance
- Export results as CSV for further analysis

### 4. Register Custom Models (Optional)
- Use the "🔧 Manage Models" tab to add custom models
- Support for newer models or custom endpoints
- Models are saved to config and persist between sessions

### 5. Add Custom Tests
- Create custom Burmese language test cases
- Specify input, expected output, category, and difficulty

## Model Management

The application now includes a comprehensive model management system:

### Built-in Models
- **OpenAI**: GPT-4o, GPT-4o-mini
- **Anthropic**: Claude-3-haiku, Claude-3-sonnet  
- **Groq**: Llama3-8b-8192, Mixtral-8x7b-32768
- **Google**: Gemini-pro

### Custom Model Registration
1. Go to "🔧 Manage Models" tab
2. Select provider (OpenAI, Anthropic, Groq, Google, or Custom)
3. Enter exact model name (e.g., "gpt-4-turbo", "claude-3-opus")
4. Optionally specify custom endpoint and max tokens
5. Model is saved to config.yaml and available immediately

### Model Features
- **Refresh Models**: Click "🔄 Refresh Models" in sidebar after adding
- **Remove Models**: Delete custom models with 🗑️ button
- **Provider Info**: Documentation links and available models
- **API Key Status**: Visual indicators for configured providers

## Test Categories

1. **Grammar**: Burmese grammar understanding and analysis
2. **Translation**: English-Burmese and Burmese-English translation
3. **Sentiment**: Emotion and sentiment analysis in Burmese text
4. **Cultural Context**: Myanmar-specific cultural knowledge
5. **Comprehension**: Reading comprehension and logical reasoning
6. **Text Generation**: Creative and structured text generation

## Built-in Test Cases

The tool includes pre-built test cases covering:
- Basic grammar identification (verbs, nouns, sentence structure)
- Common greetings and phrases translation
- Sentiment analysis of Burmese expressions
- Cultural events and traditions (e.g., Thingyan Water Festival)
- Simple math word problems in Burmese
- And more...

## Scoring System

- **Accuracy**: Similarity between expected and actual output (0-1)
- **Response Time**: Time taken to generate response (seconds)
- **Difficulty Weight**: Easy (1x), Medium (1.5x), Hard (2x)

## Adding More Models

To add support for new AI providers:

1. Update `config.yaml` with new model configurations
2. Add API client initialization in `model_registry.py`
3. Create query method in `ai_interface.py`

## Contributing

Feel free to contribute more Burmese test cases, improve scoring algorithms, or add support for additional AI models. Each file should remain under 100 lines to maintain modularity.

## License

MIT License - Feel free to use and modify for your needs.
