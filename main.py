#!/usr/bin/env python
import sys
import asyncio
from crew import process_user_input, run_execution

def run():
    """
    Run the crew with sample inputs.
    """
    inputs = {
        "items": ["Anchor milk 1L x2", "Eggs 12", "Keeri Samba 5kg"],
        "budget_lkr": 8000,
        "location": "Maharagama",
        "constraints": {"allergens": ["peanut"], "brands_preferred": ["Anchor"], "vendor_limit": 2},
        "delivery_window": ["2025-08-26T16:00:00+05:30", "2025-08-26T20:00:00+05:30"]
    }

    # Convert items to dicts
    item_list = []
    for i in inputs["items"]:
        parts = i.split(" x")
        name_qty = parts[0].split()
        quantity = int(parts[1]) if len(parts) > 1 else 1
        name = " ".join(name_qty[1:])
        unit = "pcs"
        item_list.append({"name": name, "quantity": quantity, "unit": unit})

    result = asyncio.run(process_user_input(item_list=item_list))
    print(result)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: main.py <command>")
        sys.exit(1)

    command = sys.argv[1]
    if command == "run":
        run()
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)
