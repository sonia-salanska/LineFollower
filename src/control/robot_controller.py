import numpy as np
from src.control.vision import BaseLineDetector
from src.control.pid import PIDController

class LineFollowerController:
    def __init__(
        self, detector: BaseLineDetector,
        pid: PIDController,
        base_speed: float = 40.0,
        deadband: float = 0.03
    ) -> None:
        self._detector = detector
        self._pid = pid
        self._base_speed = base_speed
        self._deadband = deadband
        self._lost_line_counter: int = 0
        self._max_lost_frames: int = 3
        self._last_correction: float = 0.0

    def compute_motor_speeds(self, frame:np.ndarray | None, dt: float) -> tuple[float, float] | None:
        error = self._detector.compute_line_error(frame)

        if error is None:
            self._lost_line_counter += 1
            if self._lost_line_counter <= self._max_lost_frames:
                correction = self._last_correction
            else:
                return None
        else:
            self._lost_line_counter = 0

            if abs(error) < self._deadband:
                error = 0.0

            correction = self._pid.compute(error, dt)
            self._last_correction = correction

        left_speed = self._base_speed + correction
        right_speed = self._base_speed - correction

        return left_speed, right_speed

    def reset_pid(self) -> None:
        self._pid.reset()
        self._last_correction = 0.0
        self._lost_line_counter = 0
