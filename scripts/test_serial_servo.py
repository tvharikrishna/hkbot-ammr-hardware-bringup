from hkbot.controller import HkbotController


# ============================================================
# ARM SERVO TEST
# ============================================================
# Joint Mapping
# Joint 1 -> ID 5 (Base)
# Range : 0° to 270°

# Joint 2 -> ID 3 (Shoulder)
# Range : 50° to 180°

# Joint 3 -> ID 4 (Elbow)
# Range : 0° to 180°

# Joint 4 -> ID 1 (Wrist)
# Range : 0° to 180°

# Joint 5 -> ID 6 (End Effector)
# Range : 0° to 149°

# Home Pose
# Base          = 0°
# Shoulder      = 180°
# Elbow         = 0°
# Wrist         = 90°
# End Effector  = 149°
# ============================================================


def main():
    robot = HkbotController()

    print("\n========== ARM TEST ==========\n")

    HOME_POSE = {
        5: 0,      # Base (0-270)
        3: 180,    # Shoulder (50-180)
        4: 0,      # Elbow (0-180)
        1: 90,     # Wrist (0-180)
        6: 149,    # End Effector (0-149)
    }

    print("Moving to Home Pose...\n")

    for servo_id, angle in HOME_POSE.items():
        robot.bot.set_uart_servo_angle(
            servo_id,
            angle,
            run_time=3000
        )

    print("Home pose command sent.")

    print("\n========== TEST COMPLETE ==========\n")


if __name__ == "__main__":
    main()