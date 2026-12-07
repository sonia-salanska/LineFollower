from abc import ABC, abstractmethod
import time
import numpy as np
from picamera2 import Picamera2


class BaseCameraAdapter(ABC):
    @property
    @abstractmethod
    def width(self) -> int:
        pass

    @property
    @abstractmethod
    def height(self) -> int:
        pass

    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def read_frame(self) -> np.ndarray | None:
        pass

    @abstractmethod
    def release(self) -> None:
        pass


class PiCamera2Adapter(BaseCameraAdapter):
    def __init__(self, width: int = 320, height: int = 240) -> None:
        self._width: int = width
        self._height: int = height
        self._is_running: bool = False

        self._picam2 = Picamera2()
        config = self._picam2.create_video_configuration(
            main={"size": (self._width, self._height), "format": "RGB888"}
        )
        self._picam2.configure(config)

    @property
    def width(self) -> int:
        return self._width

    @property
    def height(self) -> int:
        return self._height

    def start(self) -> None:
        if not self._is_running:
            self._picam2.start()
            time.sleep(0.5)
            self._is_running = True

    def stop(self) -> None:
        if self._is_running:
            self._picam2.stop()
            self._is_running = False

    def read_frame(self) -> np.ndarray | None:
        frame = self._picam2.capture_array()
        if frame is None:
            return None
        return frame

    def release(self) -> None:
        # self._picam2.stop()
        if self._is_running:
            self.stop()
        self._picam2.close()