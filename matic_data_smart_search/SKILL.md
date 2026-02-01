---
name: Matic Trades Smart Data Search
description: Natural language market data queries. Get prices, indicators, and market data without specifying endpoints or parameters. Just ask in plain English.
parameters:
  - name: prompt
    type: string
    required: true
    description: Natural language query for market data (e.g., "what is the current price of microsoft stock", "AAPL 1D momentum", "Bitcoin RSI")
  - name: api_key
    type: string
    required: true
    secret: true
    description: Matic Trades API key from console.matictrades.com
---

# Matic Trades Smart Data Search

Uses Matic Trades `/data/execute` in SMART_SEARCH mode. The AI automatically interprets your natural language query and selects the appropriate Twelve Data endpoint with correct parameters.

**No need to know:**
- Specific endpoint names
- Parameter formats
- Symbol formats
- Interval codes

**Just ask naturally:**
- "what is the current price of microsoft stock"
- "AAPL 1D momentum"
- "Bitcoin RSI indicator"
- "TSLA Bollinger Bands"
- "current price of ETH"

**Supported Data:**
- Stock prices and quotes
- Cryptocurrency prices
- Forex rates
- Technical indicators (RSI, MACD, Bollinger Bands, etc.)
- Market data lists (stocks, crypto, ETFs, etc.)

**Note:** Market data is provided by Twelve Data. Attribution required in UI.
