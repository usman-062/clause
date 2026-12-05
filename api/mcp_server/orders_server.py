import psycopg
from fastmcp import FastMCP

mcp = FastMCP("orders-server")
DATABASE_URI = "postgresql://postgres:usmanALI%40786@localhost:5432/test"


@mcp.tool
def get_order(order_id: str):
    "Get status of one order by its order number,like scom20261001"
    with psycopg.connect(DATABASE_URI) as conn:
        row = conn.execute(
            query="SELECT * FROM orders WHERE ID = %s", params=(order_id,)
        ).fetchone()
    if row is None:
        return {"error": "order not found"}
    return {"order_id": row[0], "order_status": row[1]}


if __name__ == "__main__":
    mcp.run()
