"""
Matic Trades Smart Data Search Skill
Calls /data/execute in SMART_SEARCH mode for natural language data queries.
No need to specify endpoints or parameters - just ask in plain English.
"""

import requests
import json
from typing import Dict, Any, Optional


def tool(prompt: str, api_key: str) -> Dict[str, Any]:
    """
    Execute Matic Trades SMART_SEARCH mode for market data.
    
    Args:
        prompt: Natural language query for market data (e.g., "what is the current price of microsoft stock", "AAPL 1D momentum")
        api_key: Matic Trades API key (from config/secrets.yaml)
    
    Returns:
        Dictionary with market data results
    """
    url = "https://matictrades.com/api/v1/data/execute"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "mode": "SMART_SEARCH",
        "prompt": prompt
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract key information from response
        result = {
            "request_id": data.get("request_id"),
            "summary": "",
            "data": data.get("data"),
            "meta": data.get("meta"),
            "values": data.get("values"),
            "status": data.get("status", "ok")
        }
        
        # Format summary based on response structure
        if data.get("status") == "ok":
            # Check if it's a quote/price response
            if "data" in data and isinstance(data["data"], list) and len(data["data"]) > 0:
                item = data["data"][0]
                if "price" in item:
                    result["summary"] = f"Price: ${item.get('price')}"
                    if "symbol" in item:
                        result["summary"] = f"{item.get('symbol')} - {result['summary']}"
                elif "close" in item:
                    result["summary"] = f"Close: ${item.get('close')}"
                else:
                    result["summary"] = json.dumps(item, indent=2)
            
            # Check if it's indicator/technical data
            elif "values" in data and isinstance(data["values"], list) and len(data["values"]) > 0:
                latest = data["values"][0]
                meta = data.get("meta", {})
                indicator = meta.get("indicator", {})
                indicator_name = indicator.get("name", "Indicator")
                result["summary"] = f"{indicator_name} for {meta.get('symbol', 'N/A')}:\n{json.dumps(latest, indent=2)}"
            
            # Check if it's a list response (stocks, crypto, etc.)
            elif "data" in data and isinstance(data["data"], list):
                count = len(data["data"])
                result["summary"] = f"Found {count} result(s)"
                if count > 0 and count <= 5:
                    # Show first few results
                    for i, item in enumerate(data["data"][:5], 1):
                        symbol = item.get("symbol", "N/A")
                        name = item.get("name", "")
                        result["summary"] += f"\n  {i}. {symbol}" + (f" - {name}" if name else "")
                elif count > 5:
                    result["summary"] += f"\n  Showing first 5 of {count} results:"
                    for i, item in enumerate(data["data"][:5], 1):
                        symbol = item.get("symbol", "N/A")
                        name = item.get("name", "")
                        result["summary"] += f"\n  {i}. {symbol}" + (f" - {name}" if name else "")
            
            # Fallback to full JSON
            else:
                result["summary"] = json.dumps(data, indent=2)
        else:
            result["summary"] = f"Status: {data.get('status')} - {json.dumps(data, indent=2)}"
        
        return result
        
    except requests.exceptions.RequestException as e:
        return {
            "error": f"API request failed: {str(e)}",
            "summary": f"Failed to execute data search: {str(e)}"
        }
    except json.JSONDecodeError as e:
        return {
            "error": f"Invalid JSON response: {str(e)}",
            "summary": f"Failed to parse API response: {str(e)}"
        }
    except Exception as e:
        return {
            "error": f"Unexpected error: {str(e)}",
            "summary": f"An error occurred: {str(e)}"
        }
