class PIDController:
    def __init__(
        self,
        kp: float,
        ki: float,
        kd: float,
        min_out: float = -25.0,
        max_out: float = 25.0,
        integral_limit: float = 20.0
    ) -> None:
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self._min_out = min_out
        self._max_out = max_out
        self._integral_limit = integral_limit

        self._last_error: float = 0.0
        self._integral: float  = 0.0

    @property
    def kp(self) -> float:
        return self._kp

    @kp.setter
    def kp(self, value: float) -> None:
        if value < 0:
            raise ValueError("Proportional gain Kp cannot be negative.")
        self._kp = value

    @property
    def ki(self) -> float:
        return self._ki

    @ki.setter
    def ki(self, value: float) -> None:
        if value < 0:
            raise ValueError("Integral gain Ki cannot be negative.")
        self._ki = value

    @property
    def kd(self) -> float:
        return self._kd

    @kd.setter
    def kd(self, value: float) -> None:
        if value < 0:
            raise ValueError("Derivative gain Kd cannot be negative.")
        self._kd = value

    def compute(self, error: float, dt: float) -> float:
        if dt <= 0:
            dt = 1e-6

        self._integral += error * dt
        self._integral = max(-self._integral_limit, min(self._integral, self._integral_limit))

        derivative = (error - self._last_error) / dt

        correction = (self._kp * error) + (self._ki * self._integral) + (self._kd * derivative)

        self._last_error = error

        return max(self._min_out, min(correction, self._max_out))

    def reset(self) -> None:
        self._integral = 0.0
        self._last_error = 0.0
