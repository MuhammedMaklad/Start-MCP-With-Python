from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
import sys
import logging


# init FastMCP Server
mcp = FastMCP("weather", "1.0")

NWS_API_BASE = "https://api.weather.gov"
USER_AGENT = "weather-app/1.0"

# Helper function to fetch weather data
async def fetch_weather(url: str) -> dict[str, Any] | None:
  """Make a request to the OpenWeatherMap API to fetch weather data for a given url."""
  
  headers = {
    "User-Agent": USER_AGENT,
    "Accept": "application/geo+json"
  }
  
  async with httpx.AsyncClient() as client:
    try:
      response = await client.get(
        url, headers=headers, timeout=30.0
      )
      response.raise_for_status()
      return response.json()
    except httpx.HTTPError as e:
      logging.error(f"HTTP error occurred: {e}")
    except Exception as e:
      logging.error(f"An error occurred: {e}")
  return None

def format_alert(feature: dict) -> str:
  """Format an alert feature into a readable string."""
  props = feature["properties"]
  return f"""
    Event: {props.get("event", "Unknown")}
    Area: {props.get("areaDesc", "Unknown")}
    Severity: {props.get("severity", "Unknown")}
    Description: {props.get("description", "No description available")}
    Instructions: {props.get("instruction", "No specific instructions provided")}
    """
    
# Implement tool execution
@mcp.tool()
async def get_alerts(state:str)->str:
  """
    Get weather alerts for a specific state (US) using the NWS API.
    Args:
      state (str): The two-letter state code (e.g., "CA" for California).
  """
  url = f"{NWS_API_BASE}/alerts/active?area={state}"
  data = await fetch_weather(url)
  
  if not data or "features" not in data:
    return f"No active alerts found for {state}."
  
  if not data["features"]:
    return f"No active alerts found for {state}."
  
  alerts = [format_alert(feature) for feature in data["features"]]
  return "\n----\n".join(alerts)


@mcp.tool()
async def get_forecast(lat:float, lon:float)->str:
  """
  Get the weather forecast for a specific location (latitude and longitude) using the NWS API.
  
  Args:
    lat (float): The latitude of the location.
    lon (float): The longitude of the location.
  """
  url = f"{NWS_API_BASE}/points/{lat},{lon}"
  data = await fetch_weather(url)
  
  if not data or "properties" not in data:
    return f"Could not retrieve forecast for coordinates ({lat}, {lon})."
  
  forecast_url = data["properties"].get("forecast")
  if not forecast_url:
    return f"No forecast available for coordinates ({lat}, {lon})."
  
  forecast_data = await fetch_weather(forecast_url)
  
  if not forecast_data or "properties" not in forecast_data:
    return f"Could not retrieve forecast details for coordinates ({lat}, {lon})."
  
  periods = forecast_data["properties"].get("periods", [])
  if not periods:
    return f"No forecast periods available for coordinates ({lat}, {lon})."
  
  formatted_forecast = []
  for period in periods:
    formatted_forecast.append(f"""
      Name: {period.get("name", "Unknown")}
      Temperature: {period.get("temperature", "Unknown")} {period.get("temperatureUnit", "")}
      Wind: {period.get("windSpeed", "Unknown")} {period.get("windDirection", "")}
      Short Forecast: {period.get("shortForecast", "No short forecast available")}
      Detailed Forecast: {period.get("detailedForecast", "No detailed forecast available")}
    """)
  
  return "\n----\n".join(formatted_forecast)


# --------------------- ((Resources)) ---------------------

# @mcp.resource("file://documents/{name}")
# def read_document(name:str) -> str:
#   """Read a document from the resources directory."""
#   try:
#     with open(f"resources/{name}", "r") as file:
#       return file.read()
#   except FileNotFoundError:
#     logging.error(f"Document {name} not found in resources.")
#     return "Document not found."
  
@mcp.resource("file://documents/{name}")
def read_document(name: str) -> str:
    """Read a document by name."""
    # This would normally read from disk
    return f"Content of {name}"
  
@mcp.resource("config://settings")
def get_settings() -> str:
    """Get application settings."""
    return """{
  "theme": "dark",
  "language": "en",
  "debug": false
}"""


# --------------------- ((Prompts)) --------------------- 

@mcp.prompt(title="Code Review")
def review_code(code: str) -> str:
    return f"Please review this code:\n\n{code}"


@mcp.prompt(title="Debug Assistant")
def debug_error(error: str) -> list[base.Message]:
    return [
        base.UserMessage("I'm seeing this error:"),
        base.UserMessage(error),
        base.AssistantMessage("I'll help debug that. What have you tried so far?"),
    ]