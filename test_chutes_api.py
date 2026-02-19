"""
Test script to verify Chutes API key is working
"""
import os
import sys
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

# Load environment variables
load_dotenv()

# Get Chutes API token
chutes_api_token = os.getenv("CHUTES_API_TOKEN")

if not chutes_api_token:
    print("[ERROR] CHUTES_API_TOKEN not found in .env file")
    exit(1)

print(f"[OK] Found Chutes API token: {chutes_api_token[:20]}...")

# Test the API
try:
    llm = ChatOpenAI(
        model="Qwen/Qwen3-32B",
        api_key=chutes_api_token,
        base_url="https://llm.chutes.ai/v1",
    )
    
    print("\n[TESTING] Chutes API with a simple query...")
    response = llm.invoke(
        "Say 'Hello, Chutes API is working!' in one sentence."
    )
    
    print("\n[SUCCESS] Chutes API is working!")
    print(f"Response: {response.content}")
    
except Exception as e:
    print("\n[ERROR] Chutes API test failed")
    print(f"Error details: {e}")
    exit(1)
