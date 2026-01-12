import pyautogui
import os
import time


class Actions:
    def __init__(self):
        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.images_folder = os.path.join(self.script_dir, 'main_images')

        # Define screen regions for a 1920x1080 browser window
        self.TOP_LEFT_X = 0
        self.TOP_LEFT_Y = 0
        self.WIDTH = 1920
        self.HEIGHT = 1080
        self.FIELD_AREA = (self.TOP_LEFT_X, self.TOP_LEFT_Y,
                           self.WIDTH, self.HEIGHT)

        # Card bar coordinates (example, may need adjustment)
        self.CARD_BAR_X = 550
        self.CARD_BAR_Y = 850
        self.CARD_BAR_WIDTH = 400
        self.CARD_BAR_HEIGHT = 120

        self.card_keys = {0: '1', 1: '2', 2: '3', 3: '4'}
        self.current_card_positions = {}

    def capture_area(self, save_path):
        region = (self.TOP_LEFT_X, self.TOP_LEFT_Y, self.WIDTH, self.HEIGHT)
        screenshot = pyautogui.screenshot(region=region)
        screenshot.save(save_path)

    def capture_individual_cards(self):
        """Capture and split card bar into individual card images"""
        region = (self.CARD_BAR_X, self.CARD_BAR_Y,
                  self.CARD_BAR_WIDTH, self.CARD_BAR_HEIGHT)
        screenshot = pyautogui.screenshot(region=region)

        card_width = self.CARD_BAR_WIDTH // 4
        cards = []

        for i in range(4):
            left = i * card_width
            card_img = screenshot.crop((left, 0, left + card_width,
                                        self.CARD_BAR_HEIGHT))
            save_path = os.path.join(self.script_dir, 'screenshots',
                                     f"card_{i+1}.png")
            card_img.save(save_path)
            cards.append(save_path)

        return cards

    def count_elixir(self):
        # This is a placeholder. A robust implementation is needed.
        return 5

    def card_play(self, x, y, card_index):
        print(f"Playing card {card_index} at position ({x}, {y})")
        if card_index in self.card_keys:
            pyautogui.moveTo(x, y, duration=0.2)
            pyautogui.click()
        else:
            print(f"Invalid card index: {card_index}")

    def detect_game_end(self):
        try:
            winner_img = os.path.join(self.images_folder, "Winner.png")
            # A smaller region might be faster and more reliable
            search_region = (600, 200, 700, 400)
            location = pyautogui.locateOnScreen(
                winner_img, confidence=0.7,
                grayscale=True, region=search_region
            )

            if location:
                _, y = pyautogui.center(location)
                result = "victory" if y < 400 else "defeat"
                time.sleep(3)
                # Click the "Play Again" button at a fixed coordinate
                play_again_x, play_again_y = 960, 900
                pyautogui.moveTo(play_again_x, play_again_y, duration=0.2)
                pyautogui.click()
                return result
        except Exception as e:
            print(f"Error in game end detection: {str(e)}")
        return None

    def detect_match_over(self):
        matchover_img = os.path.join(self.images_folder, "matchover.png")
        region = (500, 300, 900, 200)
        try:
            location = pyautogui.locateOnScreen(
                matchover_img, confidence=0.7, grayscale=True, region=region
            )
            if location:
                print("Match over detected!")
                return True
        except Exception as e:
            print(f"Error locating matchover.png: {e}")
        return False
