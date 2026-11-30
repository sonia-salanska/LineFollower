from abc import ABC, abstractmethod
from src.hardware.motor import BaseMotor


class BaseMotorController(ABC):
    @property
    @abstractmethod
    def left_speed(self) -> float:
        pass

    @property
    @abstractmethod
    def right_speed(self) -> float:
        pass

    @abstractmethod
    def move(self, left_speed: float, right_speed: float) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass

class MotorController(BaseMotorController):
    def __init__(self, left_motor: BaseMotor, right_motor: BaseMotor) -> None:
        self._left_motor = left_motor
        self._right_motor = right_motor

    @property
    def left_speed(self) -> float:
        return self._left_motor.current_speed

    @property
    def right_speed(self) -> float:
        return self._right_motor.current_speed

    def move(self, left_speed: float, right_speed: float) -> None:
        self._left_motor.set_speed(left_speed)
        self._right_motor.set_speed(right_speed)

    def stop(self) -> None:
        self._left_motor.stop()
        self._right_motor.stop()

    def release(self) -> None:
        self._left_motor.release()
        self._right_motor.release()