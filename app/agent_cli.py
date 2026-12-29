"""Command-line entry point for the CloudOps Sentinel system agent."""

import sys

from app.agent import run_system_agent


def main():
    """Run a complete system investigation and print the agent response."""

    print("Starting CloudOps Sentinel system investigation...")

    result = run_system_agent()
    response = result.get("content")

    if not isinstance(response, str) or not response.strip():
        print("The agent returned an empty or invalid response.", file=sys.stderr)
        return 1

    print("\n" + response)

    error = result.get("error")
    if error:
        print(f"\nAgent error details: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
