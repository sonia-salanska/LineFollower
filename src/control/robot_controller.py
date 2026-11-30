import numpy as np
from src.control.vision import BaseLineDetector
from src.control.pid import PIDController

class LineFollowerController:
    def __init__(self, detector: BaseLineDetector, pid: PIDController, base_speed: float) -> None:
        self._detector = detector
        self._pid = pid
        self._base_speed = base_speed

    def compute_motor_speeds(self, frame:np.ndarray | None, dt: float) -> tuple[float, float] | None:
        error = self._detector.compute_line_error(frame)

        if error is None:
            return None

        correction = self._pid.compute(error, dt)
        left_speed = self._base_speed + correction
        right_speed = self._base_speed - correction

        return left_speed, right_speed

    def reset_pid(self) -> None:
        self._pid.reset()
