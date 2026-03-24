import time
import random
from pynput.keyboard import Controller, Key

# --- Configuration ---
# Add or remove keys from this list as needed.
# For special keys, use Key.key_name (e.g., Key.space, Key.enter, Key.ctrl_l, Key.shift_r)
# For regular character keys, use single quotes (e.g., 'a', 'b', '1', '!')
KEYS_TO_PRESS = [
    Key.shift_l,  # Left Shift key
    # Add more keys here, for example:
    # Key.enter,
    # 'a',
    # Key.alt_l,
]

# --- Script Logic ---
keyboard = Controller()

def press_random_key():
    """Selects a random key from KEYS_TO_PRESS and simulates pressing it."""
    key_to_press = random.choice(KEYS_TO_PRESS)
    print(f"Pressing key: {key_to_press}")
    try:
        keyboard.press(key_to_press)
        time.sleep(0.1) # Short pause to ensure key press registers
        keyboard.release(key_to_press)
        print("Key released.")
    except Exception as e:
        print(f"Error pressing key {key_to_press}: {e}")
        print("Please ensure your OS allows this script to control input devices.")
        print("On macOS, you might need to grant accessibility permissions to your terminal or IDE.")

def get_interval_settings():
    """Gets interval type and value from the user."""
    while True:
        interval_type = input("Choose interval type ('fixed' or 'random'): ").lower()
        if interval_type in ['fixed', 'random']:
            break
        print("Invalid choice. Please enter 'fixed' or 'random'.")

    if interval_type == 'fixed':
        while True:
            try:
                interval_value = float(input("Enter fixed interval in seconds (e.g., 10): "))
                if interval_value > 0:
                    return interval_type, interval_value
                print("Interval must be greater than 0.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    else: # random
        while True:
            try:
                # Ask for min and max random interval
                min_interval = float(input("Enter MINIMUM random interval in seconds (e.g., 5): "))
                max_interval = float(input("Enter MAXIMUM random interval in seconds (e.g., 30): "))
                if 0 < min_interval <= max_interval:
                    return interval_type, (min_interval, max_interval)
                print("Min interval must be positive and less than or equal to max interval.")
            except ValueError:
                print("Invalid input. Please enter numbers.")

def main():
    print("--- Keyboard Activity Simulator ---")
    print(f"Will press one of the following keys: {KEYS_TO_PRESS}")
    print("Press Ctrl+C to stop the script.")
    print("-" * 30)

    interval_type, interval_setting = get_interval_settings()

    print(f"\nStarting activity simulation...")
    print(f"Interval type: {interval_type}")
    if interval_type == 'fixed':
        print(f"Interval: {interval_setting} seconds")
    else:
        print(f"Interval: Random between {interval_setting[0]} and {interval_setting[1]} seconds")
    print("-" * 30)

    try:
        while True:
            press_random_key()
            if interval_type == 'fixed':
                wait_time = interval_setting
            else: # random
                wait_time = random.uniform(interval_setting[0], interval_setting[1])
            
            print(f"Waiting for {wait_time:.2f} seconds...")
            time.sleep(wait_time)
            print("-" * 10)

    except KeyboardInterrupt:
        print("\nScript stopped by user.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    finally:
        print("Exiting activity simulator.")

if __name__ == "__main__":
    main() 