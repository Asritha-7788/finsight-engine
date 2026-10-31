
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("FinSight Financial Tools")


@mcp.tool()
def calculate_financial_summary(
    revenue: float,
    expenses: float
) -> dict:
    """Calculate profit and profit margin from revenue and expenses."""

    profit = revenue - expenses

    margin = (
        (profit / revenue) * 100
        if revenue != 0 else 0
    )

    return {
        "revenue": revenue,
        "expenses": expenses,
        "profit": profit,
        "profit_margin": round(margin, 2)
    }


@mcp.tool()
def analyze_expense_ratio(
    revenue: float,
    expenses: float
) -> str:
    """Evaluate expenses as a percentage of revenue."""

    if revenue <= 0:
        return "Revenue must be positive for this analysis."

    ratio = (expenses / revenue) * 100

    if ratio > 80:
        return (
            f"Expenses are {ratio:.2f}% of revenue. "
            "Review major operating costs."
        )

    elif ratio > 50:
        return (
            f"Expenses are {ratio:.2f}% of revenue. "
            "Monitor spending carefully."
        )

    return (
        f"Expenses are {ratio:.2f}% of revenue. "
        "Continue monitoring cost efficiency."
    )


@mcp.tool()
def calculate_growth(
    previous_value: float,
    current_value: float
) -> dict:
    """Calculate percentage growth between two values."""

    if previous_value == 0:
        return {"error": "Previous value cannot be zero."}

    growth = (
        (current_value - previous_value)
        / abs(previous_value)
    ) * 100

    return {
        "previous_value": previous_value,
        "current_value": current_value,
        "growth_percentage": round(growth, 2)
    }


if __name__ == "__main__":
    mcp.run()
