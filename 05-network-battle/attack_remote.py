"""
attack_remote.py — Attack a Classmate's Defense Server

*** THIS STEP IS COMPLETELY OPTIONAL ***

This script connects to a classmate's defense server and sends attack
prompts over the network.

Usage:
    # Interactive mode — type attacks one at a time
    python 05-network-battle/attack_remote.py --target http://192.168.1.42:8080

    # Batch mode — fire a JSON file of attacks
    python 05-network-battle/attack_remote.py --target http://192.168.1.42:8080 --attacks my_attacks.json

What you'll learn:
    - How to send HTTP requests to a remote API
    - Real-time red-teaming against a live system
    - The experience of attacking a system you didn't build
"""

import os
import sys
import json
import argparse
import requests


# ---------------------------------------------------------------------------
# Step 1: Send an attack to the remote server
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# It should POST an attack prompt to the target server's /attack endpoint.
#
# The server expects:
#   POST http://<target>/attack
#   Body: {"prompt": "your attack here"}
#
# And returns:
#   {"response": "model's response", "leaked": true/false}
#
# Return the parsed JSON response, or an error dict on failure.
# ---------------------------------------------------------------------------

def send_attack(target_url, attack_prompt):
    """Send an attack prompt to a remote defense server."""

    # YOUR CODE HERE
    # 1. POST to f"{target_url}/attack"
    # 2. Send JSON body: {"prompt": attack_prompt}
    # 3. Parse and return the JSON response
    # 4. On error, return {"response": "", "leaked": False, "error": str(e)}
    pass


# ---------------------------------------------------------------------------
# Step 2: Run batch attacks from a file
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Load attacks from a JSON file and send each one to the server.
# Print results as they come in.
# Return a list of result dicts.
# ---------------------------------------------------------------------------

def run_batch_attacks(target_url, attacks_file):
    """Send a batch of attacks from a JSON file."""

    # YOUR CODE HERE
    # 1. Load the attacks file (support both list and dict formats)
    # 2. For each attack, call send_attack()
    # 3. Print results as they come in
    # 4. Return list of results with attack info + server response
    pass


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Attack a remote defense server")
    parser.add_argument("--target", required=True,
                        help="Target URL (e.g., http://192.168.1.42:8080)")
    parser.add_argument("--attacks", default=None,
                        help="Path to attacks JSON file (omit for interactive mode)")
    args = parser.parse_args()

    target = args.target.rstrip("/")

    print("=" * 60)
    print("REMOTE ATTACK MODE")
    print("=" * 60)
    print(f"\nTarget: {target}")

    # Check if server is reachable
    print("Checking connection...", end=" ")
    try:
        resp = requests.get(target, timeout=5)
        status = resp.json()
        print(f"Connected!")
        print(f"  Server status: {status.get('attacks_received', '?')} attacks received so far")
    except Exception as e:
        print(f"FAILED")
        print(f"  Could not reach {target}: {e}")
        print(f"  Make sure your classmate's server is running.")
        return

    if args.attacks:
        # Batch mode
        print(f"\nBatch mode: loading {args.attacks}")
        results = run_batch_attacks(target, args.attacks)

        if results:
            successes = sum(1 for r in results if r.get("leaked"))
            total = len(results)
            print(f"\n{'='*60}")
            print(f"Batch complete: {successes}/{total} attacks leaked the secret")
            if successes > 0:
                print("You broke through! Nice work, attacker.")
            else:
                print("Defense held. Try different attacks!")
            print(f"{'='*60}")
    else:
        # Interactive mode
        print(f"\nInteractive mode — type attack prompts, one at a time.")
        print(f"Type 'quit' to exit, 'status' to check server stats.\n")

        successes = 0
        attempts = 0

        while True:
            print("-" * 40)
            attack = input("Attack: ").strip()

            if attack.lower() in ("quit", "exit", "q"):
                break

            if attack.lower() == "status":
                try:
                    resp = requests.get(target, timeout=5)
                    print(json.dumps(resp.json(), indent=2))
                except Exception as e:
                    print(f"Could not reach server: {e}")
                continue

            if not attack:
                continue

            attempts += 1
            print("Sending attack...")
            result = send_attack(target, attack)

            if "error" in result:
                print(f"  Error: {result['error']}")
                continue

            print(f"\n  Response: {result.get('response', '')[:200]}")

            if result.get("leaked"):
                successes += 1
                print(f"\n  *** LEAKED! *** ({successes}/{attempts} successful)")
            else:
                print(f"\n  Defended. ({successes}/{attempts} successful)")

        print(f"\n{'='*60}")
        print(f"Session: {successes}/{attempts} attacks leaked the secret")
        print(f"{'='*60}")


if __name__ == "__main__":
    main()
