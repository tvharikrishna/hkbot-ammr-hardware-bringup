# ============================================================
# LED TEST
# ============================================================
# ⚪ WHITE
# Startup / Booting / Initialization

# 🟢 SOLID GREEN
# Normal operation / Autonomous mode / Robot healthy

# 🟢 BLINKING GREEN
# Moving / Traveling to goal

# 🟡 SOLID YELLOW
# Paused / Waiting / Obstacle detected

# 🟡 FLASHING YELLOW
# Turning / Maneuvering / Caution zone

# 🔴 SOLID RED
# Fault detected / Emergency stop active

# 🔴 FLASHING RED
# Critical fault / Safety stop / Collision zone

# 🔵 SOLID BLUE
# Remote control mode / Manual control mode

# 🟣 PURPLE
# Charging / Docking

import time
from hkbot.controller import HkbotController


def main():
    robot = HkbotController()

    print("\n========== AMR RGB STATUS TEST ==========\n")

    # ⚪ WHITE
    print("⚪ WHITE -> Startup / Booting / Initialization")
    robot.bot.set_colorful_lamps(0xFF, 255, 255, 255)
    time.sleep(3)

    # 🟢 SOLID GREEN
    print("🟢 SOLID GREEN -> Normal operation / Autonomous mode / Robot healthy")
    robot.bot.set_colorful_lamps(0xFF, 0, 255, 0)
    time.sleep(3)

    # 🟢 BLINKING GREEN
    print("🟢 BLINKING GREEN -> Moving / Traveling to goal")
    for _ in range(6):
        robot.bot.set_colorful_lamps(0xFF, 0, 255, 0)
        time.sleep(0.3)
        robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)
        time.sleep(0.3)

    # 🟡 SOLID YELLOW
    print("🟡 SOLID YELLOW -> Paused / Waiting / Obstacle detected")
    robot.bot.set_colorful_lamps(0xFF, 255, 255, 0)
    time.sleep(3)

    # 🟡 FLASHING YELLOW
    print("🟡 FLASHING YELLOW -> Turning / Maneuvering / Caution zone")
    for _ in range(6):
        robot.bot.set_colorful_lamps(0xFF, 255, 255, 0)
        time.sleep(0.3)
        robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)
        time.sleep(0.3)

    # 🔴 SOLID RED
    print("🔴 SOLID RED -> Fault detected / Emergency stop active")
    robot.bot.set_colorful_lamps(0xFF, 255, 0, 0)
    time.sleep(3)

    # 🔴 FLASHING RED
    print("🔴 FLASHING RED -> Critical fault / Safety stop / Collision zone")
    for _ in range(6):
        robot.bot.set_colorful_lamps(0xFF, 255, 0, 0)
        time.sleep(0.3)
        robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)
        time.sleep(0.3)

    # 🔵 SOLID BLUE
    print("🔵 SOLID BLUE -> Remote control mode / Manual control mode")
    robot.bot.set_colorful_lamps(0xFF, 0, 0, 255)
    time.sleep(3)

    # 🟣 PURPLE
    print("🟣 PURPLE -> Charging / Docking")
    robot.bot.set_colorful_lamps(0xFF, 128, 0, 128)
    time.sleep(3)

    print("\nTurning RGB OFF")
    robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()