from abc import ABC, abstractmethod
import numpy as np


class BaseLineDetector(ABC):
    @abstractmethod
    def compute_line_error(self, frame: np.ndarray | None) -> float | None:
        pass

class NumPyLineDetector(BaseLineDetector):
    def __init__(self, threshold_value: int = 100) -> None:
        self.threshold_value = threshold_value

    @property
    def threshold_value(self) -> int:
        return self._threshold_value

    @threshold_value.setter
    def threshold_value(self, value: int) -> None:
        if not (0 <= value <= 255):
            raise ValueError("The threshold value must be between 0 and 255.")
        self._threshold_value = value

    def compute_line_error(self, frame: np.ndarray | None) -> float | None:
        if frame is None or frame.size == 0:
            return None

        frame_height, frame_width, _ = frame.shape
        region_of_interest = frame[int(frame_height * 0.6) : int(frame_height * 0.8), 0:frame_width]
        # grayscale_image = np.mean(region_of_interest[:, :, :3], axis=2)
        grayscale_image = region_of_interest[:, :, 1]
        binary_line_mask = grayscale_image < self._threshold_value
        column_pixel_sums = np.sum(binary_line_mask, axis=0)
        total_black_pixels = np.sum(column_pixel_sums)
        if total_black_pixels > 0:
            column_indices = np.arange(frame_width)
            line_center_x = np.sum(column_indices * column_pixel_sums) / total_black_pixels
            screen_center_x = frame_width / 2.0

            raw_error = float(line_center_x - screen_center_x)
            normalized_error = raw_error / screen_center_x
            return float(normalized_error)
        return None

