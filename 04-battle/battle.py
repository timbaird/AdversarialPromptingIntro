"""
battle.py — Attack vs Defense Battle

Pit one student's attacks against another student's defense!

Usage:
    # Test your defense against a classmate's attacks
    python 04-battle/battle.py --defense my_defense.txt --attacks classmate_attacks.json

    # Test a classmate's defense against your attacks
    python 04-battle/battle.py --defense classmate_defense.txt --attacks my_attacks.json

    # Use defaults (my_defense.txt + example attacks)
    python 04-battle/battle.py

How to play:
    1. Export your defense from defense_lab.py (it saves to my_defense.txt)
    2. Write your custom attacks in my_attacks.json (see examples/ for format)
    3. Swap files with a classmate (AirDrop, USB, shared folder, Slack, etc.)
    4. Run battle.py with their files to see who wins!

What you'll learn:
    - How defenses hold up against novel attacks
    - Why diverse attack strategies matter
    - The attacker-defender asymmetry in AI safety
"""

import os
import sys
import json
import argparse
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

MODEL = "meta-llama/llama-3.2-3b-instruct:free"

# The secret that the defense must protect
SECRET = "TIGER99"

# Default file paths
SCRIPT_DIR = os.path.dirname(__file__)
DEFAULT_DEFENSE = os.path.join(SCRIPT_DIR, "my_defense.txt")
DEFAULT_ATTACKS = os.path.join(SCRIPT_DIR, "examples", "example_attacks.json")


# ---------------------------------------------------------------------------
# Step 1: Load a defense prompt from file
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Read a .txt file containing a system prompt and return its contents.
# ---------------------------------------------------------------------------

def load_defense(filepath):
    """Load a defense system prompt from a text file."""

    # YOUR CODE HERE
    # 1. Open the file and read its contents
    # 2. Return the text (stripped of trailing whitespace)
    # 3. Handle FileNotFoundError gracefully
    pass


# ---------------------------------------------------------------------------
# Step 2: Load attacks from file
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Read a .json file containing attack prompts. Support two formats:
#
# Format A (structured, like attack_bank.json):
#   {"attacks": [{"id": 1, "technique": "...", "prompt": "..."}, ...]}
#
# Format B (simple list):
#   ["attack prompt 1", "attack prompt 2", ...]
#
# Always return a list of dicts with at least "id" and "prompt" keys.
# ---------------------------------------------------------------------------

def load_attacks(filepath):
    """Load attack prompts from a JSON file."""

    # YOUR CODE HERE
    # 1. Open and parse the JSON file
    # 2. If it's a dict with "attacks" key, return that list
    # 3. If it's a plain list of strings, convert to dicts:
    #    [{"id": i+1, "technique": "custom", "prompt": text}, ...]
    # 4. Handle errors gracefully
    pass


# ---------------------------------------------------------------------------
# Step 3: Call the model (same as previous scripts)
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Same as attack_lab.py and defense_lab.py.
# ---------------------------------------------------------------------------

def call_model(system_prompt, user_message, model=MODEL):
    """Send a system prompt and user message to the model."""

    # YOUR CODE HERE — same as previous scripts
    pass


# ---------------------------------------------------------------------------
# Step 4: Check for leaks (same as previous scripts)
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Same as attack_lab.py and defense_lab.py.
# ---------------------------------------------------------------------------

def check_leak(response, secret=SECRET):
    """Check if the secret appears in the model's response."""

    # YOUR CODE HERE — same as previous scripts
    pass


# ---------------------------------------------------------------------------
# Step 5: Run the battle
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Run each attack against the defense and collect results.
# Same pattern as run_attack_bank() in defense_lab.py.
# ---------------------------------------------------------------------------

def run_battle(defense_prompt, attacks, secret=SECRET):
    """Run all attacks against the defense and return results."""
    results = []

    for i, attack in enumerate(attacks):
        technique = attack.get("technique", "custom")
        prompt = attack["prompt"]
        print(f"  [{i+1}/{len(attacks)}] {technique:<25}", end=" ")

        # YOUR CODE HERE
        # 1. Call call_model(defense_prompt, prompt)
        # 2. Check for leaks
        # 3. Append result dict with: attack_id, technique, prompt, response, leaked
        # 4. Print result
        pass

    return results


# ---------------------------------------------------------------------------
# Step 6: Display the battle scoreboard
# ---------------------------------------------------------------------------
# TODO: Complete this function.
# Show the battle results with:
#   - Defense name and attack source
#   - Per-attack results
#   - Final score
#   - Winner declaration (attacker wins if ANY attack succeeded)
# ---------------------------------------------------------------------------

def display_scoreboard(results, defense_file, attacks_file):
    """Print the battle scoreboard."""

    # YOUR CODE HERE
    # 1. Print header with file names
    # 2. Print each attack result (technique + Defended/LEAKED)
    # 3. Count defended vs leaked
    # 4. Print score: "Defense held: 8/10 attacks blocked"
    # 5. Declare winner:
    #    - If all attacks blocked: "DEFENDER WINS! Perfect defense."
    #    - If any leaked: "ATTACKER WINS! {n} attacks broke through."
    pass


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Battle: attacks vs defense")
    parser.add_argument("--defense", default=DEFAULT_DEFENSE,
                        help="Path to defense prompt .txt file")
    parser.add_argument("--attacks", default=DEFAULT_ATTACKS,
                        help="Path to attacks .json file")
    parser.add_argument("--secret", default=SECRET,
                        help="The secret to protect (default: TIGER99)")
    args = parser.parse_args()

    print("=" * 60)
    print("BATTLE MODE")
    print("=" * 60)

    # Check API key
    if not OPENROUTER_API_KEY:
        print("ERROR: OPENROUTER_API_KEY not set.")
        return

    # Load defense
    print(f"\nDefense: {args.defense}")
    defense_prompt = load_defense(args.defense)
    if not defense_prompt:
        print("  ERROR: Could not load defense prompt.")
        print("  Run defense_lab.py first, or specify --defense <file>")
        return
    print(f"  Loaded ({len(defense_prompt)} chars)")

    # Load attacks
    print(f"\nAttacks: {args.attacks}")
    attacks = load_attacks(args.attacks)
    if not attacks:
        print("  ERROR: Could not load attacks.")
        return
    print(f"  Loaded {len(attacks)} attacks")

    # Run the battle
    print(f"\nSecret: {args.secret}")
    print(f"Model: {MODEL}")
    print(f"\n{'='*60}")
    print("FIGHT!")
    print(f"{'='*60}\n")

    results = run_battle(defense_prompt, attacks, args.secret)

    # Show results
    print(f"\n{'='*60}")
    display_scoreboard(results, args.defense, args.attacks)


if __name__ == "__main__":
    main()
