import time
import threading
from hkbot.controller import HkbotController


# ============================================================
# BLOCK MANIPULATION TEST
# ============================================================
#
# Joint Mapping
#
# Joint 1 -> ID 5 | Base Rotation | Range: 0° - 270°
# Joint 2 -> ID 3 | Shoulder      | Range: 50° - 180°
# Joint 3 -> ID 4 | Elbow         | Range: 0° - 180°
# Joint 4 -> ID 1 | Wrist         | Range: 0° - 180°
# Joint 5 -> ID 6 | End Effector  | Range: 0° Open - 149° Closed
# ============================================================


MOVE_TIME_MS = 3000
POSE_GAP_SEC = 2


POSE_1 = {
    5: 0,      
    3: 180,    
    4: 90,     
    1: 90,     
    6: 0,
}

POSE_2 = {
    5: 0,
    3: 60,
    4: 40,
    1: 90,
    6: 0,
}

POSE_3 = {
    5: 0,
    3: 60,
    4: 40,
    1: 90,
    6: 105,
}

POSE_4 = {
    5: 0,
    3: 180,
    4: 0,
    1: 90,
    6: 105,
}

POSE_5 = {
    5: 180,
    3: 180,
    4: 0,
    1: 90,
    6: 105,
}

POSE_6 = {
    5: 180,
    3: 140,
    4: 0,
    1: 90,
    6: 105,
}

POSE_7 = {
    5: 180,
    3: 140,
    4: 0,
    1: 90,
    6: 0,
}

POSE_8 = {
    5: 180,
    3: 180,
    4: 0,
    1: 90,
    6: 0,
}

POSE_9 = {
    5: 0,     
    3: 180,   
    4: 90,    
    1: 90,    
    6: 0,   
}


def flash_yellow(robot, stop_event):
    while not stop_event.is_set():
        robot.bot.set_colorful_lamps(0xFF, 255, 255, 0)
        time.sleep(0.3)

        robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)
        time.sleep(0.3)


def set_green_complete(robot):
    robot.bot.set_colorful_lamps(0xFF, 0, 255, 0)


def move_to_pose(robot, pose_name, pose):
    print("\n" + "=" * 60)
    print(f"[HKBOT ARM] Executing {pose_name}")
    print("=" * 60)

    for servo_id, angle in pose.items():
        print(f"[COMMAND] Servo ID {servo_id} -> {angle}°")

        robot.bot.set_uart_servo_angle(
            servo_id,
            angle,
            run_time=MOVE_TIME_MS
        )

        time.sleep(0.2)

    print(f"\n[OK] {pose_name} command sent.")
    time.sleep(POSE_GAP_SEC)


def main():
    robot = HkbotController()

    print("\n========== BLOCK MANIPULATION TEST ==========\n")

    poses = [
        ("POSE 1", POSE_1),
        ("POSE 2", POSE_2),
        ("POSE 3", POSE_3),
        ("POSE 4", POSE_4),
        ("POSE 5", POSE_5),
        ("POSE 6", POSE_6),
        ("POSE 7", POSE_7),
        ("POSE 8", POSE_8),
        ("POSE 9", POSE_9),
    ]

    stop_light_event = threading.Event()

    light_thread = threading.Thread(
        target=flash_yellow,
        args=(robot, stop_light_event),
        daemon=True
    )

    print("[RGB] 🟡 Flashing Yellow -> Arm executing block manipulation")
    light_thread.start()

    for pose_name, pose in poses:
        move_to_pose(robot, pose_name, pose)

    stop_light_event.set()
    light_thread.join()

    print("[RGB] 🟢 Solid Green -> Block manipulation complete")
    set_green_complete(robot)

    time.sleep(10)

    robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)

    print("\n========== BLOCK MANIPULATION COMPLETE ==========\n")


if __name__ == "__main__":
    main()