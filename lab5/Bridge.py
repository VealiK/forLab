from abc import ABC, abstractmethod


class Device(ABC):

    is_enabled: bool
    level: int

    @abstractmethod
    def enable(self) -> None: ...

    @abstractmethod
    def disable(self) -> None: ...


class TV(Device):
    def __init__(self):
        self.is_enabled = False
        self.level = 15

    def enable(self) -> None:
        self.is_enabled = True
        print("Телевизор включён.")

    def disable(self) -> None:
        self.is_enabled = False
        print("Телевизор выключен.")


class AC(Device):
    def __init__(self):
        self.is_enabled = False
        self.level = 22

    def enable(self) -> None:
        self.is_enabled = True
        print("Кондиционер запущен.")

    def disable(self) -> None:
        self.is_enabled = False
        print("Кондиционер остановлен.")


class RemoteControl(ABC):

    def __init__(self, device: Device):
        self._device = device

    def toggle_power(self) -> None:
        if self._device.is_enabled:
            self._device.disable()
        else:
            self._device.enable()

    @abstractmethod
    def step_up(self) -> None: ...

    @abstractmethod
    def step_down(self) -> None: ...


class BasicRemote(RemoteControl):
    def step_up(self) -> None:
        self._device.level += 1
        print(f"[Обычный] {self._device.level}")

    def step_down(self) -> None:
        self._device.level -= 1
        print(f"[Обычный] {self._device.level}")


class ProRemote(RemoteControl):
    def step_up(self) -> None:
        self._device.level += 5
        print(f"[Pro] {self._device.level}")

    def step_down(self) -> None:
        self._device.level -= 5
        print(f"[Pro]  {self._device.level}")

    def mute_or_reset(self) -> None:
        self._device.level = 0
        print("[Pro] Значение сброшено в 0")