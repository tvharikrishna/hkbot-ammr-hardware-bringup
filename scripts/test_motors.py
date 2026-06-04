from hkbot.controller import HkbotController


def main():
    robot = HkbotController()

    print("\n========== MOTOR VALIDATION ==========\n")

    print("Testing Motor 1")
    robot.move_motors(30, 0, 0, 0, duration_sec=2)

    print("Testing Motor 2")
    robot.move_motors(0, 30, 0, 0, duration_sec=2)

    print("Testing Motor 3")
    robot.move_motors(0, 0, 30, 0, duration_sec=2)

    print("Testing Motor 4")
    robot.move_motors(0, 0, 0, 30, duration_sec=2)

    print("Testing Forward Motion")
    robot.move_motors(30, 30, 30, 30, duration_sec=2)

    print("Testing Backward Motion")
    robot.move_motors(-30, -30, -30, -30, duration_sec=2)

    print("Testing Left Rotation")
    robot.move_motors(-30, 30, -30, 30, duration_sec=2)

    print("Testing Right Rotation")
    robot.move_motors(30, -30, 30, -30, duration_sec=2)

    print("\n========== MOTOR TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()