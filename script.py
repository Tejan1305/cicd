import pyautogui
import time
import keyboard
import sys
import threading

stop_flag = False


def esc_listener():
    global stop_flag
    while True:
        if keyboard.is_pressed('esc'):
            print("\n[Stopped by ESC]")
            stop_flag = True
            sys.exit()
        time.sleep(0.002)  # faster check


print("Switch to your IDE and focus the editor window. Typing starts in 2 seconds. Press ESC to stop anytime.")
time.sleep(2)

file_path = "code2.txt"


def write_with_check(text):
    global stop_flag
    if stop_flag:
        sys.exit()
    pyautogui.write(text)  # write all at once, no delay


try:
    listener_thread = threading.Thread(target=esc_listener, daemon=True)
    listener_thread.start()

    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.read().splitlines()

    for i, line in enumerate(lines, 1):
        if stop_flag:
            sys.exit()

        stripped = line.lstrip(' ')
        indent_len = len(line) - len(stripped)
        indent_spaces = ' ' * indent_len

        print(
            f"Typing line {i}: indent={indent_len}, content={repr(stripped)}")

        # Position cursor
        if i == 1:
            pyautogui.press('home')
            time.sleep(0.005)
        else:
            pyautogui.press('end')
            pyautogui.press('enter')
            time.sleep(0.01)
            pyautogui.press('home')
            pyautogui.press('home')
            time.sleep(0.005)

        if stripped == "":
            continue

        # Type everything instantly
        write_with_check(indent_spaces + stripped)

        time.sleep(0.005)  # tiny pause to let editor process

    print("\n[Finished typing file]")

except KeyboardInterrupt:
    print("\n[Stopped by Ctrl+C]")
except Exception as e:
    print(f"\n[Error occurred: {e}]")
