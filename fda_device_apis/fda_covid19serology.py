from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_covid19serology_tools(mcp):
    """Register COVID-19 Serological Testing Evaluations related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_covid19serology_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch COVID-19 Serological Testing Evaluations data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "manufacturer:abbott" (by manufacturer)
                - "device:rapid" (by device type)
                - "antigen_cut_off_index:1.4" (by antigen cut-off)
                - "pop_n:100" (by population size)
                - "specimen_description:serum" (by specimen type)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "manufacturer:asc", "device:desc".
        """
        endpoint = f"{FDA_BASE_URL}/device/covid19serology.json"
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
    async def count_covid19serology_data(
        count_field: str,
        search: Optional[str] = None,
        limit: int = 1000
    ):
        """
        Count COVID-19 Serological Testing Evaluations data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "manufacturer", "device", "specimen_description", "antigen_cut_off_index".
            search (str): Optional search query to filter results before counting.
            limit (int): Maximum number of count results to return (default: 1000).
        """
        endpoint = f"{FDA_BASE_URL}/device/covid19serology.json"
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
