from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_classification_tools(mcp):
    """Register device classification related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_device_classification_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch device classification data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "device_class:1" (Class I devices)
                - "device_class:2" (Class II devices) 
                - "device_class:3" (Class III devices)
                - "product_code:DQO" (by product code)
                - "medical_specialty_description:radiology" (by specialty)
                - "device_name:catheter" (by device name)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "product_code:asc", "device_name:desc".
        """
        endpoint = f"{FDA_BASE_URL}/device/classification.json"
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
    async def count_device_classification_data(
        count_field: str
    ):
        """
        Count device classification data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "fei_number".
        """
        endpoint = f"{FDA_BASE_URL}/device/classification.json"
        params = {
            "count": f"openfda.{count_field}"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()
        return data
