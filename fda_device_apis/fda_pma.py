from typing import Optional
import httpx

# Constants
FDA_BASE_URL = "https://api.fda.gov"


def register_pma_tools(mcp):
    """Register PMA (Pre-market Approval) related tools with the MCP server"""
    
    @mcp.tool()
    async def fetch_pma_device_data(
        limit: int = 5,
        search: Optional[str] = None,
        skip: int = 0,
        sort: Optional[str] = None
    ):
        """
        Fetch PMA (Pre-market Approval) device data from the FDA API.
        Args:
            limit (int): The maximum number of results to return (default: 5, max: 1000).
            search (str): Search query using FDA API syntax. Examples:
                - "decision_date:[2020-01-01+TO+2023-12-31]" (date range)
                - "applicant:medtronic" (by applicant name)
                - "device_name:pacemaker" (by device name)
                - "product_code:DDD" (by product code)
                - "advisory_committee:cardiovascular" (by advisory committee)
                - "medical_specialty_description:cardiology" (by medical specialty)
            skip (int): Number of records to skip for pagination (default: 0).
            sort (str): Sort field with direction. Examples: "decision_date:desc", "applicant:asc".
        """
        endpoint = f"{FDA_BASE_URL}/device/pma.json"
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
    async def count_pma_device_data(
        count_field: str
    ):
        """
        Count PMA (Pre-market Approval) device data by specific fields from the FDA API.
        Args:
            count_field (str): Field to count by. Examples: "fei_number".
        """
        endpoint = f"{FDA_BASE_URL}/device/pma.json"
        params = {
            "count": f"openfda.{count_field}"
        }
        
        async with httpx.AsyncClient() as client:
            response = await client.get(endpoint, params=params)
            response.raise_for_status()
            data = response.json()
        return data
