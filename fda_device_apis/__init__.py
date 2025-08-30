"""
FDA Device APIs Module

This module provides access to various FDA device-related APIs including:
- 510(k) clearances
- Device classifications
- Pre-market approvals (PMA)
- Unique Device Identifiers (UDI)
- Registration and listing
- Device recalls
- COVID-19 serological testing evaluations
- Device adverse events
"""

from .fda_510k import register_510k_tools
from .fda_classification import register_classification_tools
from .fda_pma import register_pma_tools
from .fda_udi import register_udi_tools
from .fda_registrationlisting import register_registrationlisting_tools
from .fda_recall import register_recall_tools
from .fda_covid19serology import register_covid19serology_tools
from .fda_event import register_event_tools

__all__ = [
    "register_510k_tools",
    "register_classification_tools", 
    "register_pma_tools",
    "register_udi_tools",
    "register_registrationlisting_tools",
    "register_recall_tools",
    "register_covid19serology_tools",
    "register_event_tools"
]


def register_all_fda_tools(mcp):
    """
    Register all FDA device API tools with the MCP server.
    
    Args:
        mcp: FastMCP server instance
    """
    register_510k_tools(mcp)
    register_classification_tools(mcp)
    register_pma_tools(mcp)
    register_udi_tools(mcp)
    register_registrationlisting_tools(mcp)
    register_recall_tools(mcp)
    register_covid19serology_tools(mcp)
    register_event_tools(mcp)
