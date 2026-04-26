import logging
from abc import ABC, abstractmethod

logging.basicConfig(level=logging.INFO, format="%(message)s")
logger = logging.getLogger(__name__)


class Vehicle(ABC):
    def __init__(self, make: str, model: str, region_spec: str = ""):
        self.make = make
        self.model = model
        self.region_spec = region_spec

    @abstractmethod
    def start_engine(self) -> None:
        pass


class Car(Vehicle):
    def start_engine(self) -> None:
        logger.info(
            f"{self.make} {self.model} engine started. Region spec: {self.region_spec}"
        )


class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logger.info(
            f"{self.make} {self.model} engine started. Region spec: {self.region_spec}"
        )


class VenicleFactory(ABC):
    @abstractmethod
    def create_car(self, make: str, model: str) -> Vehicle:
        pass

    @abstractmethod
    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        pass


class USVehicleFactory(VenicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(make, model, "US Spec")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(make, model, "US Spec")


class EUVehicleFactory(VenicleFactory):
    def create_car(self, make: str, model: str) -> Vehicle:
        return Car(make, model, "EU Spec")

    def create_motorcycle(self, make: str, model: str) -> Vehicle:
        return Motorcycle(make, model, "EU Spec")


if __name__ == "__main__":
    us_factory = USVehicleFactory()
    eu_factory = EUVehicleFactory()

    venicle1 = us_factory.create_car("Ford", "Mustang")
    venicle1.start_engine()

    venicle2 = eu_factory.create_motorcycle("BMW", "R1250")
    venicle2.start_engine()
