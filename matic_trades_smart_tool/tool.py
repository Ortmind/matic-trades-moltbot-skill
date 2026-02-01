"""
Matic Trades Smart Tool Skill
Calls /toolbox/execute in SMART_TOOL mode with chart images enabled.
AI automatically selects the best tools (chart analysis, sentiment, news, etc.)
"""

import requests
import json
from typing import Dict, Any, Optional


def tool(prompt: str, api_key: str) -> Dict[str, Any]:
    """
    Execute Matic Trades SMART_TOOL mode with chart images.
    
    Args:
        prompt: Natural language prompt describing what to analyze
        api_key: Matic Trades API key (from config/secrets.yaml)
    
    Returns:
        Dictionary with summary, tool runs, and chart image URLs if available
    """
    url = "https://matictrades.com/api/v1/toolbox/execute"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "mode": "SMART_TOOL",
        "prompt": prompt,
        "context": {
            "include_chart_images": True
        }
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract summary and chart images from response
        result = {
            "request_id": data.get("request_id"),
            "summary": "",
            "tool_runs": [],
            "chart_images": []
        }
        
        # Process tool runs
        tool_runs = data.get("tool_runs", [])
        summaries = []
        
        for tool_run in tool_runs:
            tool_name = tool_run.get("tool_name", "unknown")
            status = tool_run.get("status", "unknown")
            output = tool_run.get("output", {})
            
            # Extract summary from output
            tool_summary = output.get("summary", "")
            if tool_summary:
                summaries.append(f"[{tool_name}]: {tool_summary}")
            
            # Extract chart images from detailed_results
            detailed_results = output.get("detailed_results", {})
            for symbol, symbol_data in detailed_results.items():
                chart_images = symbol_data.get("chart_images", [])
                for img in chart_images:
                    result["chart_images"].append({
                        "symbol": img.get("symbol"),
                        "interval": img.get("interval"),
                        "image_url": img.get("image_url")
                    })
            
            result["tool_runs"].append({
                "tool_name": tool_name,
                "status": status,
                "summary": tool_summary,
                "confidence": output.get("confidence"),
                "execution_time_ms": tool_run.get("execution_time_ms")
            })
        
        # Combine summaries
        result["summary"] = "\n\n".join(summaries) if summaries else "Analysis completed."
        
        # Add chart images info to summary if available
        if result["chart_images"]:
            image_info = f"\n\n📊 Chart Images Available: {len(result['chart_images'])} image(s)"
            for img in result["chart_images"]:
                image_info += f"\n  - {img['symbol']} ({img['interval']}): {img['image_url']}"
            result["summary"] += image_info
        
        return result
        
    except requests.exceptions.RequestException as e:
        return {
            "error": f"API request failed: {str(e)}",
            "summary": f"Failed to execute Matic Trades analysis: {str(e)}"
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
