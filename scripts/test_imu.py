import time
from hkbot.controller import HkbotController


def print_imu(robot):
    accel = robot.bot.get_accelerometer_data()
    gyro = robot.bot.get_gyroscope_data()
    mag = robot.bot.get_magnetometer_data()

    print(f"ACCEL : {accel}")
    print(f"GYRO  : {gyro}")
    print(f"MAG   : {mag}")
    print("-" * 50)


def main():
    robot = HkbotController()

    print("\n========== IMU TEST ==========\n")
    print("Move the robot for 10 seconds.\n")

    start_time = time.time()

    while time.time() - start_time < 10:
        print_imu(robot)
        time.sleep(0.2)

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()