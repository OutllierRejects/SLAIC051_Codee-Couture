#!/usr/bin/env python
import sys
from crew import SmartShoppingAssistantCrew

# This main file is intended to be a way for your to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
"items": ["Anchor milk 1L x2", "Eggs 12", "Keeri Samba 5kg"],
"budget_lkr": 8000,
"location": "Maharagama",
"constraints": {"allergens": ["peanut"], "brands_preferred": ["Anchor"], "vendor_limit": 2},
"delivery_window": ["2025-08-26T16:00:00+05:30", "2025-08-26T20:00:00+05:30"]
}
    SmartShoppingAssistantCrew().crew().kickoff(inputs=inputs)


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        'shopping_input': 'sample_value',
        'location': 'sample_value'
    }
    try:
        SmartShoppingAssistantCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        SmartShoppingAssistantCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        'shopping_input': 'sample_value',
        'location': 'sample_value'
    }
    try:
        SmartShoppingAssistantCrew().crew().test(n_iterations=int(sys.argv[1]), openai_model_name=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command> [<args>]")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    elif command == "train":
        train()
    elif command == "replay":
        replay()
    elif command == "test":
        test()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
