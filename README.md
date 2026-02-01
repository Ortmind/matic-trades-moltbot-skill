# Matic Trades Moltbot Skill Pack

Complete Moltbot integration for [Matic Trades API](https://console.matictrades.com) - an all-in-one AI trading API with natural language tools for chart analysis, social sentiment, news, data, and more.

## 🚀 Quick Start

### 1. Get Your API Key

Sign up at [console.matictrades.com](https://console.matictrades.com) and get your API key.

### 2. Install Skills

Copy the three skill folders to your Moltbot skills directory:

```bash
# Navigate to your Moltbot installation
cd /path/to/moltbot

# Copy the skills
cp -r matic_trades_smart_tool skills/
cp -r agent_charting_autonomous skills/
cp -r matic_data_smart_search skills/
```

### 3. Add API Key to Config

Add your Matic Trades API key to `config/secrets.yaml`:

```yaml
matic_trades_api_key: "your-api-key-here"
```

### 4. Restart Moltbot

Restart your Moltbot instance to load the new skills.

## 📦 Included Skills

### 1. **Matic Trades Smart Tool** (`matic_trades_smart_tool`)

AI-powered trading analysis with automatic tool selection. The AI chooses from 13+ tools including:
- Chart analysis with pattern recognition
- Social sentiment analysis
- Market news and crypto news
- Whale tracking
- Options activity
- Technical indicators

**Example Usage:**
- "Analyze NVDA chart for patterns" → Returns analysis + chart image URLs
- "Find trending crypto assets on social media" → Social sentiment + news
- "What's the sentiment around Bitcoin right now?" → Multi-tool analysis

**Features:**
- Automatic tool selection based on prompt
- Returns analyzed chart images as URLs
- Full AI insights with confidence scores

### 2. **Agent Charting Autonomous** (`agent_charting_autonomous`)

Autonomous AI agent that analyzes financial charts, draws support/resistance lines, adds indicators, and provides technical analysis.

**Example Usage:**
- "Switch to NVDA 1h chart, draw support and resistance lines, add RSI, and tell me if it is a buy or sell"
- "Analyze AAPL for support and resistance"
- "Draw trend lines on Bitcoin daily chart and identify patterns"

**Capabilities:**
- Switch symbols and timeframes
- Draw support/resistance lines
- Add technical indicators (RSI, MACD, etc.)
- Pattern detection
- Buy/sell recommendations
- Chart snapshots

**Supported Assets:** Stocks (NASDAQ/NYSE), Crypto, Forex, Futures

### 3. **Smart Data Search** (`matic_data_smart_search`)

Natural language market data queries. No need to specify endpoints or parameters - just ask in plain English.

**Example Usage:**
- "what is the current price of microsoft stock" → Returns MSFT price
- "AAPL 1D momentum" → Returns momentum indicator
- "Bitcoin RSI" → Returns RSI indicator
- "current price of ETH" → Returns Ethereum price

**Supported Data:**
- Stock prices and quotes
- Cryptocurrency prices
- Forex rates
- Technical indicators (RSI, MACD, Bollinger Bands, etc.)
- Market data lists

## 💡 Example Interactions

Once installed, your Moltbot can handle queries like:

**User:** "Analyze NVDA chart for buy/sell signals"

**Bot:** Uses `matic_trades_smart_tool` → Returns:
- Technical analysis summary
- Buy/sell recommendation
- Chart image URLs for visual reference
- Confidence scores

**User:** "What's the current price of Bitcoin?"

**Bot:** Uses `matic_data_smart_search` → Returns:
- Current BTC price
- Additional market data

**User:** "Draw support and resistance on TSLA daily chart"

**Bot:** Uses `agent_charting_autonomous` → Returns:
- Analysis with drawn lines
- Chart snapshot
- Support/resistance levels

## 🔧 Requirements

- Moltbot installation
- Python `requests` library (usually included)
- Matic Trades API key from [console.matictrades.com](https://console.matictrades.com)

## 📝 Configuration

Each skill expects the API key to be available as `matic_trades_api_key` in your Moltbot config/secrets.yaml:

```yaml
matic_trades_api_key: "your-api-key-here"
```

## 🎯 Features

- **Zero Dependencies**: Only uses standard `requests` library
- **Natural Language**: All skills accept plain English prompts
- **Chart Images**: Smart Tool returns analyzed chart image URLs
- **Automatic Selection**: AI chooses the best tools for your query
- **Multiple Assets**: Supports stocks, crypto, forex, futures
- **Easy Setup**: Copy, configure, restart - done!

## 📚 API Documentation

Full API documentation available at [Matic Trades Docs](https://docs.matictrades.com)

## 🤝 Support

- Get API key: [console.matictrades.com](https://console.matictrades.com)
- API Docs: [docs.matictrades.com](https://docs.matictrades.com)
- Issues: Open an issue on this repository

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

---

**Made for Moltbot** - The open-source, self-hosted AI assistant framework.
