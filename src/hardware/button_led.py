from abc import ABC, abstractmethod
from collections.abc import Callable
from grove.button import Button
from grove.grove_ryb_led_button import GroveLedButton


class BaseButtonLed(ABC):
    @property
    @abstractmethod
    def is_lit(self) -> bool:
        pass

    @is_lit.setter
    @abstractmethod
    def is_lit(self, state: bool) -> None:
        pass

    @abstractmethod
    def setup_events(
        self,
        on_single_click: Callable[[], None] | None = None,
        on_long_press: Callable[[], None] | None = None
    ) -> None:
        pass


class GroveButtonLed(BaseButtonLed):
    def __init__(self, pin: int = 16) -> None:
        self._pin: int = pin
        self._button: GroveLedButton = GroveLedButton(pin)
        self._is_lit: bool = False

    @property
    def pin(self) -> int:
        return self._pin

    @property
    def is_lit(self) -> bool:
        return self._is_lit

    @is_lit.setter
    def is_lit(self, state: bool) -> None:
        if not isinstance(state, bool):
            raise TypeError("The LED state must be a boolean value.")
        self._is_lit = state
        self._button.led.light(state)

    def setup_events(
        self,
        on_single_click: Callable[[], None] | None = None,
        on_long_press: Callable[[], None] | None = None
    ) -> None:
        def handle_event(index: int, event: int, tm: int) -> None:
            if event & Button.EV_SINGLE_CLICK and on_single_click:
                on_single_click()
            elif event & Button.EV_LONG_PRESS and on_long_press:
                on_long_press()

        self._button.on_event = handle_event