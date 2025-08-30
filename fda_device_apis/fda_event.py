from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_event_tools(mcp):
    """Register Device Adverse Event related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_device_event_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch Device Adverse Event data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "date_received:[2020-01-01+TO+2023-12-31]" (date range)
                - "device.brand_name:medtronic" (by device brand)
                - "device.generic_name:catheter" (by generic name)
                - "event_type:malfunction" (by event type)
                - "patient.age:65" (by patient age)
                - "manufacturer_name:abbott" (by manufacturer)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "date_received:desc", "manufacturer_name:asc".
        """
        endpoint = f"{FDA_BASE_URL}/device/event.json"
        params = {
            "limit": min(limit, 1000)  # FDA API max limit is 1000
        }
        
        # Add optional parameters if provided
        if search:
            params["search"] = search
        if skip > 0:
            params["skip"] = skip
        if sort:
            params["sort"] = sort
        
        async with httpx.AsyncClient() as client:
            response = await client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()
        return data

    @mcp.tool()
    async def count_device_event_data(
        count_field: str,
        search: Optional[str] = None,
        limit: int = 1000
    ):
        """
        Count Device Adverse Event data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "event_type", "device.brand_name", "device.generic_name", "manufacturer_name", "patient.age".
            search (str): Optional search query to filter results before counting.
            limit (int): Maximum number of count results to return (default: 1000).
        """
        endpoint = f"{FDA_BASE_URL}/device/event.json"
        params = {
            "count": count_field,
            "limit": min(limit, 1000)  # FDA API max limit is 1000
        }
        
        # Add optional search parameter if provided
        if search:
            params["search"] = search
        
        async with httpx.AsyncClient() as client:
            response = await client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()
        return data
