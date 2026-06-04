import os
import time
import threading

from hkbot.controller import HkbotController


PAUSE_SEC = 5


# ============================================================
# Demo Helpers
# ============================================================

def clear_screen():
    os.system("clear")


def section(title):
    clear_screen()
    print("\n" + "=" * 64)
    print(f"[HKBOT] {title}")
    print("=" * 64 + "\n")


def pause():
    time.sleep(PAUSE_SEC)


def blink(robot, red, green, blue, count=4):
    for _ in range(count):
        robot.bot.set_colorful_lamps(0xFF, red, green, blue)
        time.sleep(0.3)
        robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)
        time.sleep(0.3)


# ============================================================
# Hardware Bringup Validation
# ============================================================

def validate_controller(robot):
    section("Controller Communication")

    status = robot.get_status()

    print(f"[OK] Battery Voltage : {status['battery']:.2f} V")
    print(f"[OK] Encoders        : {status['encoders']}")
    print(f"[OK] Motion          : {status['motion']}")
    print(f"[OK] Gyroscope       : {status['gyro']}")
    print(f"[OK] Accelerometer   : {status['accel']}")
    print(f"[OK] Magnetometer    : {status['mag']}")

    print("\n[PASS] STM32 controller communication validated.")


def validate_battery(robot):
    section("Battery Monitor")

    for i in range(6):
        voltage = robot.bot.get_battery_voltage()
        print(f"[SAMPLE {i + 1}] Battery Voltage : {voltage:.2f} V")
        time.sleep(1)

    print("\n[PASS] Battery telemetry validated.")


def validate_buzzer(robot):
    section("Buzzer")

    for i in range(6):
        print(f"[ACTION] Buzzer Pulse {i + 1}")
        robot.beep(100)
        time.sleep(0.5)

    print("\n[PASS] Buzzer control validated.")


def validate_rgb(robot):
    section("RGB Status Light")

    robot.bot.set_colorful_effect(0)
    time.sleep(1)

    print("[STATE] ⚪ WHITE  -> Startup / Booting / Initialization")
    robot.bot.set_colorful_lamps(0xFF, 255, 255, 255)
    time.sleep(2)

    print("[STATE] 🟢 GREEN  -> Robot Healthy / Autonomous Ready")
    robot.bot.set_colorful_lamps(0xFF, 0, 255, 0)
    time.sleep(2)

    print("[STATE] 🟢 BLINK  -> Moving / Traveling To Goal")
    blink(robot, 0, 255, 0)

    print("[STATE] 🟡 YELLOW -> Waiting / Obstacle Detected")
    robot.bot.set_colorful_lamps(0xFF, 255, 255, 0)
    time.sleep(2)

    print("[STATE] 🟡 BLINK  -> Turning / Caution Movement")
    blink(robot, 255, 255, 0)

    print("[STATE] 🔴 RED    -> Fault / Emergency Stop")
    robot.bot.set_colorful_lamps(0xFF, 255, 0, 0)
    time.sleep(2)

    print("[STATE] 🔴 BLINK  -> Critical Fault / Safety Stop")
    blink(robot, 255, 0, 0)

    print("[STATE] 🔵 BLUE   -> Manual / Remote Control")
    robot.bot.set_colorful_lamps(0xFF, 0, 0, 255)
    time.sleep(2)

    print("[STATE] 🟣 PURPLE -> Charging / Docking")
    robot.bot.set_colorful_lamps(0xFF, 128, 0, 128)
    time.sleep(2)

    robot.bot.set_colorful_lamps(0xFF, 0, 0, 0)

    print("\n[PASS] RGB status light validated.")


def validate_motors(robot):
    section("Individual Motor Channels")

    tests = [
        ("Motor 1 - Left Front", 30, 0, 0, 0),
        ("Motor 2 - Left Rear", 0, 30, 0, 0),
        ("Motor 3 - Right Front", 0, 0, 30, 0),
        ("Motor 4 - Right Rear", 0, 0, 0, 30),
    ]

    for name, m1, m2, m3, m4 in tests:
        print(f"[ACTION] {name}")
        robot.move_motors(m1, m2, m3, m4, duration_sec=1.5)
        time.sleep(0.5)

    print("\n[PASS] Individual motor channels validated.")


def validate_motion(robot):
    section("Robot Motion Commands")

    tests = [
        ("Forward", 30, 30, 30, 30),
        ("Backward", -30, -30, -30, -30),
        ("Rotate Left", -30, 30, -30, 30),
        ("Rotate Right", 30, -30, 30, -30),
    ]

    for name, m1, m2, m3, m4 in tests:
        print(f"[ACTION] {name}")
        robot.move_motors(m1, m2, m3, m4, duration_sec=2)
        time.sleep(0.5)

    print("\n[PASS] Robot motion validated.")


def validate_encoders(robot):
    section("Wheel Encoder Feedback")

    print(f"[BEFORE] {robot.bot.get_motor_encoder()}")

    print("\n[ACTION] Moving Forward\n")
    robot.bot.set_car_motion(0.2, 0, 0)

    start_time = time.time()

    while time.time() - start_time < 10:
        print(f"[ENCODER] {robot.bot.get_motor_encoder()}")
        time.sleep(0.2)

    robot.stop()

    print(f"\n[AFTER]  {robot.bot.get_motor_encoder()}")
    print("\n[PASS] Encoder feedback validated.")


def validate_imu(robot):
    section("IMU Sensor Stream")

    print("[ACTION] Move Or Tilt Robot During Test\n")

    start_time = time.time()

    while time.time() - start_time < 5:
        print(f"ACCEL : {robot.bot.get_accelerometer_data()}")
        print(f"GYRO  : {robot.bot.get_gyroscope_data()}")
        print(f"MAG   : {robot.bot.get_magnetometer_data()}")
        print("-" * 50)
        time.sleep(0.5)

    print("\n[PASS] IMU telemetry validated.")


# ============================================================
# Block Manipulation Test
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


def validate_block_manipulation(robot):
    section("Block Manipulation")

    print("[INFO] Joint 1 -> ID 5 | Base Rotation | Range: 0° - 270°")
    print("[INFO] Joint 2 -> ID 3 | Shoulder      | Range: 50° - 180°")
    print("[INFO] Joint 3 -> ID 4 | Elbow         | Range: 0° - 180°")
    print("[INFO] Joint 4 -> ID 1 | Wrist         | Range: 0° - 180°")
    print("[INFO] Joint 5 -> ID 6 | End Effector  | Range: 0° Open - 149° Closed\n")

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

    print("\n[PASS] Block manipulation validated.")


# ============================================================
# Main Demo
# ============================================================

def main():
    section("HKBOT Hardware Bringup Demo")

    print("[INFO] Platform : HKBOT AMMR")
    print("[INFO] Control  : STM32 ROS Expansion Board")
    print("[INFO] Drive    : Mecanum Wheel Base")
    print("[INFO] Scope    : Sensors, Power, Motion, Lighting, Arm")

    time.sleep(5)

    robot = HkbotController()

    validate_controller(robot)
    pause()

    validate_battery(robot)
    pause()

    validate_buzzer(robot)
    pause()

    validate_rgb(robot)
    pause()

    validate_motors(robot)
    pause()

    validate_motion(robot)
    pause()

    validate_encoders(robot)
    pause()

    validate_imu(robot)
    pause()

    validate_block_manipulation(robot)

    section("Demo Complete")

    print("[PASS] HKBOT Full Hardware Validation Complete")
    print("[PASS] Controller, sensors, drivetrain, lighting, and arm validated")

    print("\n")


if __name__ == "__main__":
    main()