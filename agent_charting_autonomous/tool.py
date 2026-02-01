"""
Matic Trades Autonomous Agent Charting Skill
Calls /agent/chart/autonomous for live chart analysis with drawing capabilities.
The agent can switch symbols, draw lines, add indicators, and provide analysis.
"""

import requests
import json
from typing import Dict, Any, Optional


def tool(prompt: str, api_key: str) -> Dict[str, Any]:
    """
    Execute Matic Trades autonomous charting agent.
    
    Args:
        prompt: Natural language instruction for chart analysis (e.g., "Switch to NVDA 1h chart, draw support and resistance lines, add RSI")
        api_key: Matic Trades API key (from config/secrets.yaml)
    
    Returns:
        Dictionary with analysis, chart snapshot, and agent actions
    """
    url = "https://matictrades.com/api/v1/agent/chart/autonomous"
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "prompt": prompt
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=120)
        response.raise_for_status()
        
        data = response.json()
        
        # Extract key information from response
        result = {
            "request_id": data.get("request_id"),
            "summary": "",
            "analysis": "",
            "chart_snapshot": None,
            "actions_taken": []
        }
        
        # Extract analysis
        analysis = data.get("analysis", "")
        if analysis:
            result["analysis"] = analysis
            result["summary"] = analysis
        
        # Extract chart snapshot URL if available
        chart_snapshot = data.get("chart_snapshot")
        if chart_snapshot:
            result["chart_snapshot"] = chart_snapshot
            if isinstance(chart_snapshot, str):
                result["summary"] += f"\n\n📊 Chart Snapshot: {chart_snapshot}"
            elif isinstance(chart_snapshot, dict):
                image_url = chart_snapshot.get("image_url") or chart_snapshot.get("url")
                if image_url:
                    result["summary"] += f"\n\n📊 Chart Snapshot: {image_url}"
        
        # Extract actions taken
        actions = data.get("actions", [])
        if actions:
            result["actions_taken"] = actions
            actions_summary = "\n\nActions taken:"
            for i, action in enumerate(actions[:5], 1):  # Limit to first 5
                action_type = action.get("type", "unknown")
                action_desc = action.get("description", str(action))
                actions_summary += f"\n  {i}. {action_type}: {action_desc}"
            if len(actions) > 5:
                actions_summary += f"\n  ... and {len(actions) - 5} more actions"
            result["summary"] += actions_summary
        
        # If no summary yet, use full response
        if not result["summary"]:
            result["summary"] = json.dumps(data, indent=2)
        
        return result
        
    except requests.exceptions.RequestException as e:
        return {
            "error": f"API request failed: {str(e)}",
            "summary": f"Failed to execute autonomous charting: {str(e)}"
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
