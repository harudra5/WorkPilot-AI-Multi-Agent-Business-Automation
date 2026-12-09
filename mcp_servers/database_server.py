from mcp.server.fastmcp import FastMCP
from database.queries import get_sales_data
from database.queries import get_sales_summary

mcp = FastMCP("WorkPilot-Database")


@mcp.tool()
def fetch_sales():
    """Fetch all sales records from the business database."""
    return get_sales_data()

@mcp.tool()
def fetch_sales_summary():
    """Get total orders, units, revenue and average order value."""
    return get_sales_summary()


if __name__ == "__main__":
    mcp.run()