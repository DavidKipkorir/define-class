class Smartphone:
    """
    Base class representing a smartphone.
    Demonstrates encapsulation + inheritance readiness.
    """

    def __init__(self, brand: str, model: str, storage_gb: int):
        self.brand = brand
        self.model = model
        self.storage_gb = storage_gb

        self._battery_percent = 100         # protected-style attribute (by convention)
        self.__locked = True                # private attribute (name-mangled)

    # ----- Encapsulation: controlled access -----
    def unlock(self, pin: str) -> None:
        # Very simple demo (do NOT use like this in real systems)
        if pin == "1234":
            self.__locked = False
            print(f"{self.brand} {self.model}: Unlocked.")
        else:
            print(f"{self.brand} {self.model}: Wrong PIN.")

    def lock(self) -> None:
        self.__locked = True
        print(f"{self.brand} {self.model}: Locked.")

    def is_locked(self) -> bool:
        return self.__locked

    def battery_status(self) -> int:
        return self._battery_percent

    # ----- Behavior methods -----
    def charge(self, minutes: int) -> None:
        if minutes <= 0:
            return
        gained = minutes // 2  # demo rule: +1% per 2 minutes
        self._battery_percent = min(100, self._battery_percent + gained)
        print(f"{self.brand} {self.model}: Charged to {self._battery_percent}%.")

    def use(self, minutes: int) -> None:
        if self.__locked:
            print(f"{self.brand} {self.model}: Cannot use while locked.")
            return

        if minutes <= 0:
            return

        drained = minutes // 3  # demo rule: -1% per 3 minutes
        self._battery_percent = max(0, self._battery_percent - drained)
        print(f"{self.brand} {self.model}: Battery now {self._battery_percent}%.")

    # Polymorphism point: child classes may override this
    def device_type(self) -> str:
        return "Smartphone"


class GamingPhone(Smartphone):
    """
    Child class that inherits from Smartphone.
    Adds new attributes and overrides behavior (polymorphism).
    """

    def __init__(self, brand: str, model: str, storage_gb: int, cooling_system: str):
        super().__init__(brand, model, storage_gb)
        self.cooling_system = cooling_system
        self._performance_mode = False

    def enable_performance_mode(self) -> None:
        self._performance_mode = True
        print(f"{self.brand} {self.model}: Performance mode ON.")

    def disable_performance_mode(self) -> None:
        self._performance_mode = False
        print(f"{self.brand} {self.model}: Performance mode OFF.")

    # Overriding method to show polymorphism
    def device_type(self) -> str:
        return "GamingPhone"

    # Overriding use() to drain faster in performance mode
    def use(self, minutes: int) -> None:
        if self.is_locked():
            print(f"{self.brand} {self.model}: Cannot game while locked.")
            return

        if minutes <= 0:
            return

        # Faster drain if performance mode is on
        if self._performance_mode:
            drained = minutes // 2  # stronger drain
        else:
            drained = minutes // 3

        self._battery_percent = max(0, self._battery_percent - drained)
        mode = "Performance" if self._performance_mode else "Normal"
        print(f"{self.brand} {self.model} ({mode}): Battery now {self._battery_percent}%.")


# ---------------- DEMO ----------------
if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "Fold 3", 256)
    phone2 = GamingPhone("Asus", "ROG Phone", 512, "Vapor Chamber")

    print(phone1.device_type())  # Smartphone
    print(phone2.device_type())  # GamingPhone (polymorphism)

    phone1.use(30)               # locked, cannot use
    phone1.unlock("1234")
    phone1.use(30)
    phone1.charge(20)

    phone2.unlock("1234")
    phone2.enable_performance_mode()
    phone2.use(30)
