#!/usr/bin/env python
import argparse
import json

from src.utils.config import RobotConfig
from src.hardware.robot import LineFollower
from src.control.vision import NumPyLineDetector
from src.control.pid import PIDController
from src.control.robot_controller import LineFollowerController
from src.core.robot_app import RobotApplication


def main() -> None:
    # config = RobotConfig.from_json("config.json")
    # robot = LineFollower(config)
    # detector = NumPyLineDetector(threshold_value=config.control.threshold_value)
    # pid = PIDController(
    #     kp=config.control.default_kp,
    #     ki=config.control.default_ki,
    #     kd=config.control.default_kd,
    #     min_out=config.control.pid_min_out,
    #     max_out=config.control.pid_max_out,
    #     integral_limit=config.control.pid_integral_limit
    # )
    # controller = LineFollowerController(detector, pid, base_speed=config.control.base_speed)
    # app = RobotApplication(config, robot, controller)

    # app.run()

    # TEST VERSION:
    parser = argparse.ArgumentParser(description="Robot Line Follower - Sterowanie PID")
    parser.add_argument("--config", type=str, default="config.json", help="Ścieżka do pliku konfiguracyjnego JSON")
    parser.add_argument("--kp", type=float, help="Wzmocnienie proporcjonalne Kp")
    parser.add_argument("--ki", type=float, help="Wzmocnienie całkujące Ki")
    parser.add_argument("--kd", type=float, help="Wzmocnienie różniczkujące Kd")
    parser.add_argument("--speed", type=float, help="Prędkość bazowa robota")
    parser.add_argument("--threshold", type=int, help="Próg binaryzacji kamery (0-255)")

    args = parser.parse_args()
    with open(args.config, "r", encoding="utf-8") as f:
        data = json.load(f)

    if args.kp is not None:
        data["control"]["default_kp"] = args.kp
    if args.ki is not None:
        data["control"]["default_ki"] = args.ki
    if args.kd is not None:
        data["control"]["default_kd"] = args.kd
    if args.speed is not None:
        data["control"]["base_speed"] = args.speed
    if args.threshold is not None:
        data["control"]["threshold_value"] = args.threshold

    hardware_data = data["hardware"]
    motor_data = hardware_data.pop("motors")
    from src.utils.config import MotorConfig, HardwareConfig, ControlConfig
    motor_config = MotorConfig(**motor_data)
    hardware_config = HardwareConfig(motors=motor_config, **hardware_data)
    control_config = ControlConfig(**data["control"])
    config = RobotConfig(hardware=hardware_config, control=control_config)

    robot = LineFollower(config)
    detector = NumPyLineDetector(threshold_value=config.control.threshold_value)
    pid = PIDController(
        kp=config.control.default_kp,
        ki=config.control.default_ki,
        kd=config.control.default_kd,
        min_out=config.control.pid_min_out,
        max_out=config.control.pid_max_out,
        integral_limit=config.control.pid_integral_limit
    )
    controller = LineFollowerController(detector, pid, base_speed=config.control.base_speed)
    app = RobotApplication(config, robot, controller)

    app.run()

if __name__ == "__main__":
    main()