import time
from hkbot.controller import HkbotController


def print_encoders(robot):
    encoders = robot.bot.get_motor_encoder()
    print(f"Encoders: {encoders}")


def main():
    robot = HkbotController()

    print("\n========== ENCODER TEST ==========\n")

    print("Initial:")
    print_encoders(robot)

    print("\nMoving forward...\n")

    robot.bot.set_car_motion(0.2, 0, 0)

    for _ in range(20):
        print_encoders(robot)
        time.sleep(0.2)

    robot.stop()

    print("\nFinal:")
    print_encoders(robot)

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()