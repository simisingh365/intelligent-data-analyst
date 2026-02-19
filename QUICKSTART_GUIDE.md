# 🚀 Quick Start Guide - Intelligent Data Analyst

## ✅ Your Chutes API is Working!

Your Chutes API token has been tested and is working correctly. The test confirmed:
- API token is valid
- Connection to `https://llm.chutes.ai/v1` is successful
- Model `Qwen/Qwen3-32B` is accessible

## 📋 How to Use the Application

### Step 1: Start the Application

The app is already running at:
- **Local URL**: http://localhost:8501
- **Network URL**: http://192.168.1.100:8501

### Step 2: Configure LLM Provider

In the **sidebar**, you'll see:

1. **Provider dropdown** - Select "Chutes" (should be default)
2. **Chutes API Token** - Your token is auto-loaded from `.env`
3. **Model dropdown** - Choose from:
   - `Qwen/Qwen3-32B` (recommended)
   - `meta-llama/Llama-3.3-70B-Instruct`
   - `Qwen/Qwen2.5-72B-Instruct`
   - `mistralai/Mistral-Small-24B-Instruct-2501`

### Step 3: Load Sample Data

The project includes sample datasets in the `data/` folder:

1. **bike_sales_data.csv** - Sales data for analysis
2. **churn_data.csv** - Customer churn dataset
3. **northwind.db** - SQL database with sample data

**To load data:**
1. Click "Load Data" in the sidebar
2. Browse to `d:/IDA/data/`
3. Select a CSV file (e.g., `bike_sales_data.csv`)
4. Click "Load"

### Step 4: Chat with Your Data

Once data is loaded, you can ask questions like:

**Data Exploration:**
- "Show me the first 10 rows"
- "What columns are in this dataset?"
- "Give me summary statistics"

**Data Cleaning:**
- "Check for missing values"
- "Remove duplicate rows"
- "Fill missing values with mean"

**Data Visualization:**
- "Create a bar chart of sales by territory"
- "Show me a correlation heatmap"
- "Plot sales trends over time"

**Data Analysis:**
- "What are the top 5 products by sales?"
- "Calculate average sales by region"
- "Find outliers in the price column"

### Step 5: View Analytics Dashboard

Click on **"Analytics"** in the sidebar to see:
- Total executions
- Average LLM latency
- Token usage
- Cost tracking
- Agent performance metrics

## 🎯 Example Workflows

### Workflow 1: Sales Analysis
```
1. Load: bike_sales_data.csv
2. Ask: "Show me summary statistics"
3. Ask: "Create a bar chart of sales by territory"
4. Ask: "What are the top 5 products?"
```

### Workflow 2: Churn Prediction Prep
```
1. Load: churn_data.csv
2. Ask: "Check for missing values"
3. Ask: "Show correlation with churn"
4. Ask: "Create features for modeling"
```

### Workflow 3: SQL Database Query
```
1. Connect to: northwind.db
2. Ask: "Show me all tables"
3. Ask: "Get top 10 customers by orders"
4. Ask: "Visualize sales by category"
```

## 🔧 Troubleshooting

### Issue: "Please enter your Chutes API token"
**Solution**: Make sure `.env` file has `CHUTES_API_TOKEN` set (not `CHUTES_API_KEY`)

### Issue: Red labels in VS Code
**Solution**: These are just linting warnings (line length). They don't affect functionality.

### Issue: Deprecation warnings about `use_container_width`
**Solution**: These are Streamlit warnings. The app still works fine.

## 📚 Advanced Features

### Pipeline Studio
- Visual pipeline editor
- Save and load projects
- Export reproducible scripts
- Multi-dataset workflows

### Agent Types Available
1. **Data Loader Agent** - Load CSV, Excel, SQL data
2. **Data Cleaning Agent** - Handle missing values, duplicates
3. **Data Wrangling Agent** - Transform and reshape data
4. **Data Visualization Agent** - Create charts and plots
5. **EDA Tools Agent** - Exploratory data analysis
6. **Feature Engineering Agent** - Create new features
7. **SQL Database Agent** - Query databases
8. **H2O ML Agent** - AutoML modeling
9. **MLflow Tools Agent** - Experiment tracking
10. **Supervisor Agent** - Orchestrates other agents

## 💡 Tips

1. **Start Simple**: Begin with basic queries to understand how agents work
2. **Be Specific**: Clear instructions get better results
3. **Iterate**: Refine your queries based on agent responses
4. **Save Projects**: Use the save feature to preserve your work
5. **Check Analytics**: Monitor your usage and costs

## 🆘 Need Help?

- Check `examples/` folder for Jupyter notebooks with detailed examples
- Review `apps/ai-pipeline-studio-app/README.md` for app-specific docs
- See agent examples in `examples/` directory

## 🎉 You're Ready!

Your Chutes API is configured and working. Start by loading a dataset and asking questions!
