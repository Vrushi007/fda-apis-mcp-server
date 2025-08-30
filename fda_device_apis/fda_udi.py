from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_udi_tools(mcp):
    """Register UDI (Unique Device Identifier) related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_udi_device_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch UDI (Unique Device Identifier) device data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "device_description:catheter" (by device description)
                - "brand_name:acme" (by brand name)
                - "company_name:medtronic" (by company name)
                - "device_count_in_base_package:1" (by device count)
                - "publish_date:[2020-01-01+TO+2023-12-31]" (date range)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "publish_date:desc", "company_name:asc".
        """
        endpoint = f"{FDA_BASE_URL}/device/udi.json"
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