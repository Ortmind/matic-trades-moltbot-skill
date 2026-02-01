---
name: Matic Trades Smart Tool
description: AI-powered trading analysis with automatic tool selection. Analyzes charts, sentiment, news, and more. Returns insights plus analyzed chart image URLs.
parameters:
  - name: prompt
    type: string
    required: true
    description: Natural language prompt describing what you want to analyze (e.g., "Analyze NVDA chart for patterns", "Find trending crypto assets on social media")
  - name: api_key
    type: string
    required: true
    secret: true
    description: Matic Trades API key from console.matictrades.com
---

# Matic Trades Smart Tool

Uses Matic Trades `/toolbox/execute` in SMART_TOOL mode. The AI automatically selects the best tools from 13+ available options including:
- Chart analysis with pattern recognition
- Social sentiment analysis
- Market news and crypto news
- Whale tracking
- Options activity
- Technical indicators
- And more

**Features:**
- Automatic tool selection based on your prompt
- Returns analyzed chart images as URLs
- Full AI insights with confidence scores
- Supports stocks, crypto, forex, and more

**Example Prompts:**
- "Analyze NVDA chart for buy/sell signals"
- "Find trending crypto assets on social media"
- "What's the sentiment around Bitcoin right now?"
- "Compare TSLA and AAPL charts"
