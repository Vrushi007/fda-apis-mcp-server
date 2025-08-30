from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_recall_tools(mcp):
    """Register Device Recall related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_device_recall_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch Device Recall data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "recall_initiation_date:[2020-01-01+TO+2023-12-31]" (date range)
                - "classification:class+i" (by recall class)
                - "product_description:catheter" (by product description)
                - "recalling_firm:medtronic" (by recalling firm)
                - "reason_for_recall:malfunction" (by recall reason)
                - "status:ongoing" (by recall status)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "recall_initiation_date:desc", "recalling_firm:asc".
        """
        endpoint = f"{FDA_BASE_URL}/device/recall.json"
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
    async def count_device_recall_data(
        count_field: str,
        search: Optional[str] = None,
        limit: int = 1000
    ):
        """
        Count Device Recall data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "classification", "recalling_firm", "product_description", "reason_for_recall", "status".
            search (str): Optional search query to filter results before counting.
            limit (int): Maximum number of count results to return (default: 1000).
        """
        endpoint = f"{FDA_BASE_URL}/device/recall.json"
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
