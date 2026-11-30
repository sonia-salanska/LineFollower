import time
from src.utils.config import RobotConfig
from src.hardware.motor import Motor


def main() -> None:
    config = RobotConfig.from_json("config.json")
    m_cfg = config.hardware.motors

    left_motor = Motor(
        in1_pin=m_cfg.in1_left,
        in2_pin=m_cfg.in2_left,
        pwm_pin=m_cfg.pwm_left,
        freq=m_cfg.pwm_frequency,
        min_speed=m_cfg.min_speed,
        max_speed=m_cfg.max_speed
    )
    right_motor = Motor(
        in1_pin=m_cfg.in1_right,
        in2_pin=m_cfg.in2_right,
        pwm_pin=m_cfg.pwm_right,
        freq=m_cfg.pwm_frequency,
        min_speed=m_cfg.min_speed,
        max_speed=m_cfg.max_speed
    )

    print("=== TEST SILNIKÓW (Wyznaczenie Base Speed) ===")
    test_speed = 35.0

    try:
        print(f"Jadę prosto z prędkością PWM {test_speed}% przez 2 sekundy...")
        left_motor.set_speed(test_speed)
        right_motor.set_speed(test_speed)
        time.sleep(2.0)

        print("Zatrzymywanie silników.")
        left_motor.stop()
        right_motor.stop()

    finally:
        left_motor.release()
        right_motor.release()


if __name__ == "__main__":
    main()