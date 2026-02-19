"""
Analytics Dashboard Page
Displays agent usage statistics, cost tracking, and performance metrics.
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from typing import List, Dict, Any
import json
import os

# Page configuration
st.set_page_config(
    page_title="Agent Analytics Dashboard",
    page_icon=":bar_chart:",
    layout="wide"
)

# Constants
ANALYTICS_DATA_FILE = "analytics_data.json"
DEFAULT_DATE_RANGE_DAYS = 30


def load_analytics_data() -> List[Dict[str, Any]]:
    """Load analytics data from JSON file."""
    if os.path.exists(ANALYTICS_DATA_FILE):
        try:
            with open(ANALYTICS_DATA_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def generate_sample_data() -> List[Dict[str, Any]]:
    """Generate sample data for demonstration purposes."""
    agents = [
        "Data Loader Agent",
        "Data Cleaning Agent",
        "Data Wrangling Agent",
        "Data Visualization Agent",
        "EDA Tools Agent",
        "Feature Engineering Agent",
        "SQL Database Agent",
        "H2O ML Agent",
        "MLflow Tools Agent",
        "Supervisor Agent"
    ]
    providers = ["chutes", "groq", "openrouter", "ollama", "together"]
    
    data = []
    base_date = datetime.now()
    
    for i in range(100):
        date = base_date - timedelta(days=i % 30, hours=i % 24)
        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "timestamp": date.isoformat(),
            "agent_name": agents[i % len(agents)],
            "provider": providers[i % len(providers)],
            "tokens_used": 1000 + (i * 50) % 5000,
            "cost_usd": round(0.01 + (i * 0.005) % 0.5, 4),
            "latency_ms": 500 + (i * 100) % 3000,
            "success": i % 10 != 0  # 90% success rate
        })
    
    return data


def filter_data_by_date_range(
    data: List[Dict[str, Any]], 
    start_date: datetime, 
    end_date: datetime
) -> List[Dict[str, Any]]:
    """Filter analytics data by date range."""
    filtered = []
    for record in data:
        record_date = datetime.fromisoformat(record["timestamp"])
        if start_date <= record_date <= end_date:
            filtered.append(record)
    return filtered


def calculate_metrics(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Calculate aggregate metrics from analytics data."""
    if not data:
        return {
            "total_executions": 0,
            "avg_latency_ms": 0,
            "total_tokens": 0,
            "total_cost_usd": 0.0
        }
    
    total_executions = len(data)
    avg_latency_ms = sum(d["latency_ms"] for d in data) / total_executions
    total_tokens = sum(d["tokens_used"] for d in data)
    total_cost_usd = sum(d["cost_usd"] for d in data)
    
    return {
        "total_executions": total_executions,
        "avg_latency_ms": round(avg_latency_ms, 2),
        "total_tokens": total_tokens,
        "total_cost_usd": round(total_cost_usd, 4)
    }


def create_agent_usage_chart(data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Create dataframe for agent usage over time chart."""
    df = pd.DataFrame(data)
    df["date"] = pd.to_datetime(df["date"])
    
    # Group by date and agent, count executions
    usage_df = df.groupby(["date", "agent_name"]).size().reset_index(name="executions")
    usage_df = usage_df.pivot(index="date", columns="agent_name", values="executions").fillna(0)
    
    return usage_df


def create_provider_comparison_table(data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Create provider comparison summary table."""
    df = pd.DataFrame(data)
    
    provider_stats = df.groupby("provider").agg({
        "tokens_used": "sum",
        "cost_usd": "sum",
        "latency_ms": "mean"
    }).reset_index()
    
    provider_stats.columns = ["Provider", "Total Tokens", "Total Cost ($)", "Avg Latency (ms)"]
    provider_stats["Total Cost ($)"] = provider_stats["Total Cost ($)"].round(4)
    provider_stats["Avg Latency (ms)"] = provider_stats["Avg Latency (ms)"].round(2)
    
    return provider_stats.sort_values("Total Cost ($)", ascending=False)


def create_top_agents_chart(data: List[Dict[str, Any]]) -> pd.DataFrame:
    """Create top 10 most used agents chart data."""
    df = pd.DataFrame(data)
    
    agent_counts = df.groupby("agent_name").size().reset_index(name="executions")
    top_agents = agent_counts.nlargest(10, "executions")
    top_agents = top_agents.sort_values("executions", ascending=True)
    top_agents = top_agents.set_index("agent_name")
    
    return top_agents


def create_recent_executions_table(data: List[Dict[str, Any]], limit: int = 20) -> pd.DataFrame:
    """Create recent executions table."""
    df = pd.DataFrame(data)
    
    # Sort by timestamp descending
    df = df.sort_values("timestamp", ascending=False).head(limit)
    
    # Format for display
    display_df = df[["date", "agent_name", "provider", "tokens_used", "cost_usd", "success"]].copy()
    display_df.columns = ["Date", "Agent Name", "Provider", "Tokens", "Cost ($)", "Success"]
    display_df["Success"] = display_df["Success"].apply(lambda x: "Yes" if x else "No")
    display_df["Cost ($)"] = display_df["Cost ($)"].round(4)
    
    return display_df


# Main page content
st.title("Agent Analytics Dashboard")

# Date range filter
st.subheader("Date Range Filter")
col1, col2 = st.columns(2)

with col1:
    start_date = st.date_input(
        "Start Date",
        value=datetime.now() - timedelta(days=DEFAULT_DATE_RANGE_DAYS),
        max_value=datetime.now()
    )

with col2:
    end_date = st.date_input(
        "End Date",
        value=datetime.now(),
        max_value=datetime.now()
    )

# Convert to datetime for filtering
start_datetime = datetime.combine(start_date, datetime.min.time())
end_datetime = datetime.combine(end_date, datetime.max.time())

# Load data
raw_data = load_analytics_data()

# For demo purposes, generate sample data if no real data exists
if not raw_data:
    raw_data = generate_sample_data()

# Filter by date range
filtered_data = filter_data_by_date_range(raw_data, start_datetime, end_datetime)

# Check if data exists
if not filtered_data:
    st.warning("No analytics data available yet. Run some agents to see statistics.")
    st.stop()

# Calculate and display metrics
st.subheader("Summary Metrics")
metrics = calculate_metrics(filtered_data)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Executions", f"{metrics['total_executions']:,}")

with col2:
    st.metric("Avg LLM Latency", f"{metrics['avg_latency_ms']:,.0f} ms")

with col3:
    st.metric("Total Tokens Used", f"{metrics['total_tokens']:,}")

with col4:
    st.metric("Total Cost", f"${metrics['total_cost_usd']:,.2f}")

st.divider()

# Agent usage over time chart
st.subheader("Agent Usage Over Time")
usage_chart_data = create_agent_usage_chart(filtered_data)
st.bar_chart(usage_chart_data, use_container_width=True)

st.divider()

# Provider comparison table
st.subheader("Provider Comparison")
provider_table = create_provider_comparison_table(filtered_data)
st.table(provider_table)

st.divider()

# Top 10 most used agents
st.subheader("Top 10 Most Used Agents")
top_agents_data = create_top_agents_chart(filtered_data)
st.bar_chart(top_agents_data, use_container_width=True)

st.divider()

# Recent executions table
st.subheader("Recent Executions (Last 20)")
recent_table = create_recent_executions_table(filtered_data, limit=20)
st.table(recent_table)

# Footer
st.divider()
st.caption(f"Analytics data from {start_date} to {end_date} | Total records: {len(filtered_data)}")
