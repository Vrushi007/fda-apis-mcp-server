from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_registrationlisting_tools(mcp):
    """Register Registration and Listing related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_registrationlisting_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch Registration and Listing data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "proprietary_name:catheter" (by proprietary name)
                - "establishment_type:manufacturer" (by establishment type)
                - "registration.owner_operator.firm_name:medtronic" (by firm name)
                - "registration.fei_number:12345678" (by FEI number)
                - "products.product_code:DQO" (by product code)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "proprietary_name:asc", "establishment_type:desc".
        """
        endpoint = f"{FDA_BASE_URL}/device/registrationlisting.json"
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
    async def count_registrationlisting_data(
        count_field: str,
        search: Optional[str] = None,
        limit: int = 1000
    ):
        """
        Count Registration and Listing data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "establishment_type", "proprietary_name", "registration.owner_operator.firm_name", "products.product_code".
            search (str): Optional search query to filter results before counting.
            limit (int): Maximum number of count results to return (default: 1000).
        """
        endpoint = f"{FDA_BASE_URL}/device/registrationlisting.json"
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
