import time
from hkbot.controller import HkbotController


def main():
    robot = HkbotController()

    print("\n========== BUZZER TEST ==========\n")

    for i in range(6):
        print(f"Beep {i+1}")
        robot.beep(100)
        time.sleep(0.5)

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()