import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any


@dataclass(frozen=True)
class MotorConfig:
    in1_left: int
    in2_left: int
    pwm_left: int
    in1_right: int
    in2_right: int
    pwm_right: int
    pwm_frequency: int
    max_speed: float
    min_speed: float


@dataclass(frozen=True)
class HardwareConfig:
    button_pin: int
    motors: MotorConfig
    camera_width: int
    camera_height: int


@dataclass(frozen=True)
class ControlConfig:
    base_speed: float
    default_kp: float
    default_ki: float
    default_kd: float
    pid_min_out: float
    pid_max_out: float
    pid_integral_limit: float
    threshold_value: int
    loop_interval: float
    line_loss_timeout: float


@dataclass(frozen=True)
class RobotConfig:
    hardware: HardwareConfig
    control: ControlConfig

    @classmethod
    def from_json(cls, filepath: str = "config.json") -> "RobotConfig":
        path = Path(filepath)
        if not path.is_file():
            raise FileNotFoundError(f"Configuration file not found: {filepath}")

        with open(path, "r", encoding="utf-8") as f:
            data: Dict[str, Any] = json.load(f)

        hardware_data = data["hardware"]
        motor_data = hardware_data.pop("motors")
        motor_config = MotorConfig(**motor_data)
        hardware_config = HardwareConfig(motors=motor_config, **hardware_data)

        control_config = ControlConfig(**data["control"])

        return cls(hardware=hardware_config, control=control_config)