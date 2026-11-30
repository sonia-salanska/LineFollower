#!/usr/bin/env python


from src.utils.config import RobotConfig
from src.hardware.robot import LineFollower
from src.control.vision import NumPyLineDetector
from src.control.pid import PIDController
from src.control.robot_controller import LineFollowerController
from src.core.robot_app import RobotApplication


def main() -> None:
    config = RobotConfig.from_json("config.json")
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