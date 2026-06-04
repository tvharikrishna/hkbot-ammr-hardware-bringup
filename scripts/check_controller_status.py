import time
from hkbot.controller import HkbotController


def main():
    robot = HkbotController()

    time.sleep(1)

    print("\n========== CONTROLLER STATUS ==========\n")

    print("Battery :", robot.bot.get_battery_voltage())
    print("Encoders:", robot.bot.get_motor_encoder())
    print("Gyro    :", robot.bot.get_gyroscope_data())
    print("Accel   :", robot.bot.get_accelerometer_data())
    print("Mag     :", robot.bot.get_magnetometer_data())

    print("\nController communication test complete.\n")


if __name__ == "__main__":
    main()