<div align="center">
  <a href="https://github.com/simisingh365/intelligent-data-analyst"><img src="https://img.shields.io/github/stars/simisingh365/intelligent-data-analyst?style=for-the-badge" alt="GitHub Repo stars"></a>
  <a href="https://github.com/simisingh365/intelligent-data-analyst/blob/main/LICENSE"><img src="https://img.shields.io/github/license/simisingh365/intelligent-data-analyst.svg?style=for-the-badge" alt="license"></a>
</div>

# Intelligent Data Analyst

**Enhanced by Simran Singh - Multi-provider LLM support (including Chutes.ai), cost tracking, and analytics dashboard**

Intelligent Data Analyst is a Python library of specialized agents for common data science workflows, plus a flagship app: **AI Pipeline Studio**. The Studio turns your work into a visual, reproducible pipeline, while the AI team handles data loading, cleaning, visualization, and modeling.

This enhanced version includes **multi-provider LLM support**, a new **analytics dashboard**, and **cost tracking features** to help you monitor and optimize your AI usage.

**Status:** Beta. Breaking changes may occur until 0.1.0.

[**Please ⭐ us on GitHub (it takes 2 seconds and means a lot).**](https://github.com/simisingh365/intelligent-data-analyst)

## AI Pipeline Studio (Flagship App)

AI Pipeline Studio is the main example of the Intelligent Data Analyst in action.

![AI Pipeline Studio](/img/apps/ai_pipeline_studio_app.jpg)

Highlights:
- Pipeline-first workspace: Visual Editor, Table, Chart, EDA, Code, Model, Predictions, MLflow
- Manual + AI steps with lineage and reproducible scripts
- Multi-dataset handling and merge workflows
- Project saves: metadata-only or full-data
- Storage footprint controls and rehydrate workflows

Run it:
```bash
streamlit run apps/ai-pipeline-studio-app/app.py
```

Full app docs: `apps/ai-pipeline-studio-app/README.md`

## Quickstart

### Requirements
- Python 3.10+
- OpenAI API key (or Ollama for local models)

### Install the app and library
Clone the repo and install in editable mode:
```bash
pip install -e .
```

### Environment Setup
Copy the example environment file and configure your API keys:
```bash
cp .env.example .env
```

Edit `.env` with your preferred LLM provider credentials:
```env
# Supported providers - choose one or more
OPENAI_API_KEY=your_openai_key
GROQ_API_KEY=your_groq_key          # Free tier available
OPENROUTER_API_KEY=your_key         # Free models available
ANTHROPIC_API_KEY=your_anthropic_key

# For local models (no API key needed)
# Use Ollama - see "Use Ollama (Local LLM)" section below
```

**Free Provider Options:**
- **Groq**: Offers free tier with fast inference using Llama models
- **OpenRouter**: Provides access to free and paid models from multiple providers
- **Ollama**: Run models locally with no API costs (see setup instructions below)

### Run the AI Pipeline Studio app
```bash
streamlit run apps/ai-pipeline-studio-app/app.py
```

## Library Overview

The repository includes both the **AI Pipeline Studio** app and the underlying **Intelligent Data Analyst** library. The library provides agent building blocks and multi-agent workflows for:
- Data loading and inspection
- Cleaning, wrangling, and feature engineering
- Visualization and EDA
- Modeling and evaluation (H2O + MLflow tools)
- SQL database interaction

This enhanced version adds:
- **Multi-provider LLM support** - Switch between OpenAI, Groq, OpenRouter, Anthropic, and Ollama seamlessly
- **Analytics dashboard** - Track usage patterns, agent performance, and workflow metrics
- **Cost tracking** - Monitor API costs, set budgets, and receive alerts

### Agents (Snapshot)

Agent examples live in `examples/`. Notable agents:
- Data Loader Tools Agent
- Data Wrangling Agent
- Data Cleaning Agent
- Data Visualization Agent
- EDA Tools Agent
- Feature Engineering Agent
- SQL Database Agent
- H2O ML Agent
- MLflow Tools Agent
- Multi-agent workflows (e.g., Pandas Data Analyst, SQL Data Analyst)
- Supervisor Agent (oversees other agents)
- Custom tools for data science tasks

## Apps

See all apps in `apps/`. Notable apps:
- AI Pipeline Studio: `apps/ai-pipeline-studio-app/`
- EDA Explorer App: `apps/exploratory-copilot-app/`
- Pandas Data Analyst App: `apps/pandas-data-analyst-app/`

## Use OpenAI

```python
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(
    model_name="gpt-4.1-mini",
)
```

## Use Ollama (Local LLM)

```bash
ollama serve
ollama pull llama3.1:8b
```

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.1:8b",
)
```

## Next-Gen AI Agentic Workshop

Want to learn how to build AI agents and AI apps for real data science workflows? Join my next‑gen AI workshop:
https://learn.business-science.io/ai-register

---

## 🚀 My Enhancements

This section documents the enhancements added to the original project by Simran Singh.

### 1. Multi-Provider LLM Support

Seamlessly switch between multiple LLM providers based on your needs:

**Supported Providers:**
- **Chutes.ai** - Primary provider with cost-effective access to various models
- **OpenAI** - GPT-4, GPT-4 Turbo, GPT-3.5 Turbo
- **Groq** - Llama, Mixtral models with ultra-fast inference
- **OpenRouter** - Access to 100+ models from various providers
- **Anthropic** - Claude 3 family (Opus, Sonnet, Haiku)
- **Ollama** - Local models for privacy and cost savings

**Key Features:**
- Easy provider switching via environment variables
- Unified interface across all providers
- Automatic fallback configuration
- Provider-specific optimizations

### 2. Analytics Dashboard

Track and visualize your AI-powered data science workflows:

**What It Tracks:**
- Agent execution times and success rates
- Query patterns and frequency
- Dataset operations performed
- Model training metrics

**Visualizations:**
- Real-time usage charts
- Agent performance comparisons
- Workflow efficiency metrics
- Historical trend analysis

### 3. Cost Tracking

Monitor and control your LLM API spending:

**Monitoring Features:**
- Per-session cost tracking
- Cost breakdown by agent and operation
- Token usage analytics
- Historical cost reports

**Budget Alerts:**
- Set daily/weekly/monthly budget limits
- Email notifications when approaching limits
- Automatic throttling options
- Cost optimization recommendations
