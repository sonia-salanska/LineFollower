from abc import ABC, abstractmethod
import numpy as np

from src.utils.config import RobotConfig
from src.hardware.motor import Motor
from src.hardware.motor_controller import BaseMotorController, MotorController
from src.hardware.camera_adapter import BaseCameraAdapter, PiCamera2Adapter
from src.hardware.button_led import BaseButtonLed, GroveButtonLed


class BaseRobot(ABC):
    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def get_frame(self) -> np.ndarray | None:
        pass

    @abstractmethod
    def drive(self, left_speed: float, right_speed: float) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass

class LineFollower(BaseRobot):
    def __init__(self, config: RobotConfig) -> None:
        self.cfg = config

        left_motor = Motor(
            in1_pin=config.hardware.motors.in1_left,
            in2_pin=config.hardware.motors.in2_left,
            pwm_pin=config.hardware.motors.pwm_left,
            freq=config.hardware.motors.pwm_frequency,
            min_speed=config.hardware.motors.min_speed,
            max_speed=config.hardware.motors.max_speed
        )

        right_motor = Motor(
            in1_pin=config.hardware.motors.in1_right,
            in2_pin=config.hardware.motors.in2_right,
            pwm_pin=config.hardware.motors.pwm_right,
            freq=config.hardware.motors.pwm_frequency,
            min_speed=config.hardware.motors.min_speed,
            max_speed=config.hardware.motors.max_speed
        )

        self._motors: BaseMotorController = MotorController(left_motor, right_motor)
        self._camera: BaseCameraAdapter = PiCamera2Adapter(
            width=config.hardware.camera_width,
            height=config.hardware.camera_height
        )
        self._button: BaseButtonLed = GroveButtonLed(pin=config.hardware.button_pin)

    @property
    def motors(self) -> BaseMotorController:
        return self._motors

    @property
    def button(self) -> BaseButtonLed:
        return self._button

    def start(self) -> None:
        self._camera.start()
        self._button.is_lit = True

    def get_frame(self) -> np.ndarray | None:
        return self._camera.read_frame()

    def drive(self, left_speed: float, right_speed: float) -> None:
        self._motors.move(left_speed, right_speed)

    def stop(self) -> None:
        self._motors.stop()
        self._camera.stop()
        self._button.is_lit = False

    def release(self) -> None:
        self.stop()
        self._camera.release()
        self._motors.release()