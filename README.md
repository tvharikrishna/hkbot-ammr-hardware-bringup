# HKBOT AMMR

**Hardware Bringup & Validation Before Compute Integration**

HKBOT AMMR (Autonomous Mobile Manipulation Robot) is a robotics platform developed to establish a reliable hardware foundation before integrating onboard compute, telemetry infrastructure, observability systems, and autonomous robotics software.

This repository contains the hardware validation utilities, calibration tools, and demonstration programs used during the bringup process.

---

## Project Objective

Before deploying advanced robotics software, every subsystem must first be validated independently.

The objective of this phase was to:

* Verify controller communication
* Verify sensor telemetry
* Verify actuator functionality
* Verify manipulator operation
* Validate robot motion
* Establish repeatable hardware testing procedures

This phase focuses entirely on hardware reliability and system validation.

---

## Hardware Platform

### Mobile Base

* STM32 ROS Expansion Controller
* 4-Wheel Mecanum Drive
* Encoder Motors

### Manipulator

* 5-DOF Serial Bus Servo Arm

#### Joint Mapping

| Joint   | Servo ID | Function      |
| ------- | -------- | ------------- |
| Joint 1 | ID 5     | Base Rotation |
| Joint 2 | ID 3     | Shoulder      |
| Joint 3 | ID 4     | Elbow         |
| Joint 4 | ID 1     | Wrist         |
| Joint 5 | ID 6     | End Effector  |

### Sensors

* Battery Voltage Monitor
* Wheel Encoders
* Accelerometer
* Gyroscope
* Magnetometer

### Human Machine Interface

* RGB Status Light
* Buzzer

---

## Repository Structure

```text
hkbot/
├── config.py
├── controller.py

scripts/
├── check_controller_status.py
├── test_battery.py
├── test_buzzer.py
├── test_rgb.py
├── test_motors.py
├── test_encoders.py
├── test_imu.py
├── test_servo.py
├── test_serial_servo.py
├── test_block_manipulation.py
└── demo_full_hardware_bringup.py
```

---

## Validation Programs

### check_controller_status.py

Validates communication with the STM32 controller and verifies telemetry reception.

### test_battery.py

Validates battery voltage monitoring and power telemetry.

### test_buzzer.py

Validates buzzer functionality and controller output channels.

### test_rgb.py

Validates RGB status light operation and robot state indicators.

### test_motors.py

Validates individual motor channels, wheel direction, and drive mapping.

### test_encoders.py

Validates wheel encoder feedback during robot motion.

### test_imu.py

Validates accelerometer, gyroscope, and magnetometer telemetry.

### test_servo.py

Scans connected serial bus servos and verifies servo communication.

### test_serial_servo.py

Moves the manipulator to a calibrated home position and validates joint control.

### test_block_manipulation.py

Executes a predefined block manipulation sequence using multiple arm poses.

### demo_full_hardware_bringup.py

Runs a complete end-to-end validation sequence covering all robot subsystems.

---

## Validated Subsystems

### Battery

Validated:

* Battery voltage telemetry
* Power monitoring

---

### Buzzer

Validated:

* Audible alert functionality
* Controller output control

---

### RGB Status Light

Validated:

* RGB hardware
* State indication logic
* Color control
* Blink patterns

Robot states implemented:

| State              | Meaning                  |
| ------------------ | ------------------------ |
| ⚪ White            | Startup / Initialization |
| 🟢 Green           | Robot Healthy            |
| 🟢 Blinking Green  | Moving                   |
| 🟡 Yellow          | Waiting                  |
| 🟡 Flashing Yellow | Manipulator Active       |
| 🔵 Blue            | Manual Control           |
| 🔴 Red             | Fault                    |
| 🔴 Flashing Red    | Critical Fault           |
| 🟣 Purple          | Charging                 |

---

### Motors

Validated:

* Motor wiring
* Motor direction
* Motor channel mapping

---

### Motion

Validated:

* Forward motion
* Reverse motion
* Left rotation
* Right rotation

---

### Encoders

Validated:

* Encoder feedback
* Encoder telemetry
* Motion tracking

---

### IMU

Validated:

* Accelerometer
* Gyroscope
* Magnetometer

---

### Manipulator

Validated:

* Bus servo communication
* Joint mapping
* Workspace verification
* Manipulator calibration

---

### Block Manipulation

Validated:

* Multi-pose arm control
* Pick sequence
* Grip sequence
* Transfer sequence
* Release sequence
* Return-home sequence

---

## Engineering Challenges

### Servo Workspace Limitations

Most servos used in the manipulator provide approximately:

```text
0° → 180°
```

while the base servo supports a larger range.

This reduced the reachable workspace of the arm.

To improve usable motion:

* Servo horns were repositioned manually
* Joint reference positions were recalibrated
* Shoulder and elbow alignment were adjusted
* Workspace coverage was optimized through mechanical tuning

This allowed the manipulator to achieve the required pick-and-place workspace without replacing hardware.

---

### Servo Identification

After arm assembly and calibration, servo IDs no longer matched the physical joint layout.

Each servo was scanned and mapped manually to reconstruct the manipulator kinematic chain.

Final joint mapping was validated through repeated motion testing.

---

### Mechanical Integration

Additional effort was required for:

* Cable routing
* RGB light integration
* Arm mounting
* Collision avoidance
* Workspace verification

The platform was repeatedly adjusted and validated throughout the bringup process.

---

## Hardware Bringup Demonstration

The complete validation sequence includes:

```text
Battery

Buzzer

RGB Light

Motors

Motion

Encoders

IMU

Manipulator

Block Manipulation

Hardware Bringup Complete
```

---

## Phase 1 Outcome

Completed:

* Controller Communication Validation
* Battery Validation
* Buzzer Validation
* RGB Light Validation
* Motor Validation
* Motion Validation
* Encoder Validation
* IMU Validation
* Manipulator Calibration
* Block Manipulation Validation

### Result

A fully validated Autonomous Mobile Manipulation Robot hardware platform prepared for compute integration and future robotics software development.

---

## Developer

**T V Hari Krishna**

HK Robot Labs