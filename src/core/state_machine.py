from enum import Enum, auto


class RobotState(Enum):
    IDLE = auto()
    RUNNING = auto()
    LINE_LOST = auto()
    ERROR = auto()


class StateMachine:
    def __init__(self, initial_state: RobotState = RobotState.IDLE) -> None:
        self._current_state: RobotState = initial_state

    @property
    def current_state(self) -> RobotState:
        return self._current_state

    @current_state.setter
    def current_state(self, new_state: RobotState) -> None:
        if not isinstance(new_state, RobotState):
            raise TypeError("The new state must be an instance of the RobotState class.")
        self._current_state = new_state

    def toggle_run(self) -> RobotState:
        if self._current_state in (RobotState.RUNNING, RobotState.LINE_LOST):
            self._current_state = RobotState.IDLE
        else:
            self._current_state = RobotState.RUNNING
        return self._current_state