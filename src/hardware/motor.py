from abc import ABC, abstractmethod
import RPi.GPIO as GPIO


class BaseMotor(ABC):
    @property
    @abstractmethod
    def current_speed(self) -> float:
        pass

    @abstractmethod
    def set_speed(self, speed: float) -> float:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass


class Motor(BaseMotor):
    def __init__(
        self,
        in1_pin: int,
        in2_pin: int,
        pwm_pin: int,
        freq: int,
        min_speed: float,
        max_speed: float,
    ) -> None:
        self._in1 = in1_pin
        self._in2 = in2_pin
        self._pwm_pin = pwm_pin
        self._min_speed = min_speed
        self._max_speed = max_speed
        self._current_speed: float = 0.0

        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)

        GPIO.setup(self._in1, GPIO.OUT)
        GPIO.setup(self._in2, GPIO.OUT)
        GPIO.setup(self._pwm_pin, GPIO.OUT)

        self._pwm = GPIO.PWM(self._pwm_pin, freq)
        self._pwm.start(0)

    @property
    def current_speed(self) -> float:
        return self._current_speed

    def set_speed(self, speed: float) -> float:
        limited_speed = max(self._min_speed, min(self._max_speed, speed))
        self._current_speed = limited_speed

        if limited_speed > 0:
            GPIO.output(self._in1, GPIO.HIGH)
            GPIO.output(self._in2, GPIO.LOW)
            self._pwm.ChangeDutyCycle(limited_speed)
        elif limited_speed < 0:
            GPIO.output(self._in1, GPIO.LOW)
            GPIO.output(self._in2, GPIO.HIGH)
            self._pwm.ChangeDutyCycle(abs(limited_speed))
        else:
            GPIO.output(self._in1, GPIO.LOW)
            GPIO.output(self._in2, GPIO.LOW)
            self._pwm.ChangeDutyCycle(0)

        return limited_speed

    def stop(self) -> None:
        self.set_speed(0.0)

    def release(self) -> None:
        self.stop()
        self._pwm.stop()
        
        GPIO.cleanup([self._in1, self._in2, self._pwm_pin])