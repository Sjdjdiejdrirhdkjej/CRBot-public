import os
import time
import argparse
from env import ClashRoyaleEnv


def test_card_detection(url):
    env = ClashRoyaleEnv(game_url=url)

    print("Testing card detection...")
    print("-" * 50)

    # Test 1: Detect cards
    print("\n1. Detecting cards...")
    cards = env.detect_cards_in_hand()
    print(f"Detected cards: {cards}")

    if not cards or all(c == "Unknown" for c in cards):
        print("No valid cards detected. Stopping test.")
        return

    # Test 2: Check card positions
    print("\nCard positions in hand:")
    for i, card_name in enumerate(cards):
        print(f"Card '{card_name}' is in position {i}")

    # Test 3: Try to play each card
    print("\nTesting card placement...")
    for i, card in enumerate(cards):
        if card != "Unknown":
            print(f"\nTrying to play card: {card} from position {i}")
            x = env.actions.WIDTH // 2
            y = env.actions.HEIGHT * 3 // 4
            # Use the index 'i' to play the card
            env.actions.card_play(x, y, i)
            time.sleep(2)  # Wait between card plays


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Test card detection in Clash Royale.")
    parser.add_argument("--url", type=str, required=True,
                        help="The URL of the game session.")
    args = parser.parse_args()
    test_card_detection(args.url)
