---
name: Matic Trades Autonomous Agent Charting
description: Autonomous AI agent that analyzes financial charts, draws support/resistance lines, adds indicators, and provides technical analysis. Returns analysis plus chart snapshots.
parameters:
  - name: prompt
    type: string
    required: true
    description: Natural language instruction for chart analysis (e.g., "Switch to NVDA 1h chart, draw support and resistance lines, add RSI, and tell me if it is a buy or sell")
  - name: api_key
    type: string
    required: true
    secret: true
    description: Matic Trades API key from console.matictrades.com
---

# Matic Trades Autonomous Agent Charting

Uses Matic Trades `/agent/chart/autonomous` endpoint. The agent leases a headless TradingView chart worker and can:
- Switch symbols and timeframes
- Draw support/resistance lines
- Add technical indicators (RSI, MACD, etc.)
- Perform pattern detection
- Provide buy/sell recommendations
- Return chart snapshots

**Supported Assets:**
- Stocks (NASDAQ/NYSE)
- Cryptocurrencies
- Forex pairs
- Futures

**Example Prompts:**
- "Switch to NVDA 1h chart, draw support and resistance lines, add RSI, and tell me if it is a buy or sell"
- "Analyze AAPL for support and resistance"
- "Draw trend lines on Bitcoin daily chart and identify patterns"
- "Compare TSLA and AAPL charts with RSI indicators"

**Note:** This counts as 1 AI Tool run per request.
