import time
from src.utils.config import RobotConfig
from src.hardware.robot import BaseRobot
from src.core.state_machine import StateMachine, RobotState
from src.control.robot_controller import LineFollowerController

class RobotApplication:
    def __init__(
        self,
        config: RobotConfig,
        robot: BaseRobot,
        controller: LineFollowerController
    ) -> None:
        self._config = config
        self._robot = robot
        self._controller = controller
        self._state_machine = StateMachine(RobotState.IDLE)

        self._line_lost_timestamp: float = 0.0

        self._robot.button.setup_events(
            on_single_click=self._on_single_click,
            on_long_press=self._on_long_press
        )

    def _on_single_click(self) -> None:
        new_state = self._state_machine.toggle_run()

        if new_state == RobotState.RUNNING:
            self._robot.start()
        else:
            self._robot.stop()
            self._controller.reset_pid()

    def _on_long_press(self) -> None:
        self._robot.stop()
        self._controller.reset_pid()
        self._state_machine.current_state = RobotState.IDLE

    def run(self) -> None:
        last_time = time.time()

        try:
            while True:
                loop_start = time.time()
                dt = loop_start - last_time
                last_time = loop_start

                if self._state_machine.current_state not in (RobotState.RUNNING, RobotState.LINE_LOST):
                    time.sleep(0.05)
                    continue

                frame = self._robot.get_frame()
                if frame is None:
                    self._state_machine.current_state = RobotState.ERROR
                    self._robot.stop()
                    break
                
                speeds = self._controller.compute_motor_speeds(frame, dt)

                if speeds is not None:
                    self._state_machine.current_state = RobotState.RUNNING
                    self._line_lost_timestamp = 0.0

                    left_speed, right_speed = speeds
                    self._robot.drive(left_speed, right_speed)
                else:
                    current_time = time.time()

                    if self._state_machine.current_state == RobotState.RUNNING:
                        if self._line_lost_timestamp == 0.0:
                            self._line_lost_timestamp = current_time

                        if (current_time - self._line_lost_timestamp) > self._config.control.line_loss_timeout:
                            self._state_machine.current_state = RobotState.LINE_LOST
                            self._controller.reset_pid()
                            self._robot.motors.stop()

                elapsed = time.time() - loop_start
                sleep_time = self._config.control.loop_interval - elapsed
                if sleep_time > 0:
                    time.sleep(sleep_time)
        except KeyboardInterrupt:
            pass

        finally:
            self._robot.stop()
            self._robot.release()

