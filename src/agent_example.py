"""Example Strands agent demonstrating basic tool usage and conversation."""

from strands import Agent, tool


@tool
def get_weather(location: str) -> str:
    """Get the current weather for a location.

    Args:
        location: City name to get weather for.

    Returns:
        A string describing the weather conditions.
    """
    # Stub implementation — replace with a real API call
    return f"Weather in {location}: Sunny, 22°C"


@tool
def calculate_tip(bill_amount: float, tip_percent: float) -> str:
    """Calculate the tip for a restaurant bill.

    Args:
        bill_amount: The total bill amount in dollars.
        tip_percent: The tip percentage (e.g. 18 for 18%).

    Returns:
        A string with the tip amount and total.
    """
    if bill_amount < 0:
        raise ValueError("Bill amount must be non-negative")
    if tip_percent < 0:
        raise ValueError("Tip percent must be non-negative")

    tip = bill_amount * (tip_percent / 100)
    total = bill_amount + tip
    return f"Tip: ${tip:.2f}, Total: ${total:.2f}"


def main() -> None:
    """Create and run a simple Strands agent."""
    # --- Default: Amazon Bedrock (requires AWS_BEDROCK_API_KEY) ---
    agent = Agent(
        tools=[get_weather, calculate_tip],
        system_prompt="You are a helpful assistant that can check weather and calculate tips.",
    )

    # --- Alternative: Anthropic (requires ANTHROPIC_API_KEY) ---
    # from strands.models.anthropic import AnthropicModel
    # import os
    # model = AnthropicModel(
    #     client_args={"api_key": os.environ["ANTHROPIC_API_KEY"]},
    #     model_id="claude-sonnet-4-20250514",
    #     max_tokens=1024,
    # )
    # agent = Agent(
    #     model=model,
    #     tools=[get_weather, calculate_tip],
    #     system_prompt="You are a helpful assistant.",
    # )

    # Run a query — the agent will automatically pick the right tool
    response = agent("What's the weather like in Tokyo?")
    print(response)

    # Multi-turn: the agent remembers context
    response = agent("Now calculate a 20% tip on a $85 dinner bill")
    print(response)


if __name__ == "__main__":
    main()
