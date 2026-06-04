import time
from hkbot.controller import HkbotController


def main():
    robot = HkbotController()

    print("\n========== BATTERY STATUS ==========\n")

    for i in range(3):
        voltage = robot.bot.get_battery_voltage()
        print(f"Reading {i+1}: {voltage:.2f} V")
        time.sleep(1)

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()