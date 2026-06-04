import time
from Rosmaster_Lib import Rosmaster
from hkbot.config import SERIAL_PORT, DEFAULT_DEBUG


class HkbotController:
    """
    HKBOT Controller Wrapper

    Responsibilities:
    - Connect to STM32 controller board
    - Enable telemetry auto-reporting
    - Provide helper APIs for motors, motion, buzzer, and status
    """

    def __init__(self, port=SERIAL_PORT, debug=DEFAULT_DEBUG):
        """
        Initialize controller connection.

        Args:
            port: Serial device path.
            debug: Enable Rosmaster debug output.
        """

        self.port = port
        self.debug = debug

        # Connect to controller board
        self.bot = Rosmaster(
            com=self.port,
            debug=self.debug
        )

        # Start telemetry receive thread
        self.bot.create_receive_threading()

        time.sleep(1)

        # Enable automatic sensor reporting
        self.bot.set_auto_report_state(True)

    def enable_auto_report(self):
        """
        Enable automatic telemetry reporting.

        Required for:
        - IMU data
        - Encoder data
        - Motion data
        - Battery data
        """

        self.bot.set_auto_report_state(True)
        time.sleep(1)

    def get_status(self):
        """
        Read controller telemetry.

        Returns:
            dict containing:
            - battery voltage
            - encoder values
            - motion data
            - gyroscope data
            - accelerometer data
            - magnetometer data
        """

        return {
            "battery": self.bot.get_battery_voltage(),
            "encoders": self.bot.get_motor_encoder(),
            "motion": self.bot.get_motion_data(),
            "gyro": self.bot.get_gyroscope_data(),
            "accel": self.bot.get_accelerometer_data(),
            "mag": self.bot.get_magnetometer_data(),
        }

    def beep(self, duration_ms=100):
        """
        Activate onboard buzzer.

        Args:
            duration_ms: Buzzer duration in milliseconds.
        """

        self.bot.set_beep(duration_ms)

    def stop(self):
        """
        Emergency stop.

        Stops:
        - Direct motor control
        - Velocity-based motion control
        """

        self.bot.set_motor(0, 0, 0, 0)
        self.bot.set_car_motion(0, 0, 0)

    def move_motors(self, m1, m2, m3, m4, duration_sec=1.0):
        """
        Direct PWM motor control.

        Motor Mapping:
            Motor 1 -> Left Front
            Motor 2 -> Left Rear
            Motor 3 -> Right Front
            Motor 4 -> Right Rear

        Speed Range:
            -100 to 100

        Args:
            m1, m2, m3, m4: Motor PWM values.
            duration_sec: Motion duration.
        """

        try:
            self.bot.set_motor(
                m1,
                m2,
                m3,
                m4
            )

            time.sleep(duration_sec)

        finally:
            self.stop()

    def move_robot(self, vx, vy, vz, duration_sec=1.0):
        """
        Velocity-based robot motion control.

        Args:
            vx:
                Forward/backward velocity (m/s)

            vy:
                Left/right velocity (m/s)

            vz:
                Angular velocity (rad/s)

            duration_sec:
                Motion duration
        """

        try:
            self.bot.set_car_motion(
                vx,
                vy,
                vz
            )

            time.sleep(duration_sec)

        finally:
            self.stop()