from abc import ABC, abstractmethod

class Transport(ABC):
    @abstractmethod
    def delivery(self):
        pass


class Bike(Transport):
    def delivery(self):
        print("Доставка велосипедом")


class Scooter(Transport):
    def delivery(self):
        print("Доставка самокатом")


class Package(ABC):
    @abstractmethod
    def pack(self):
        pass


class BikePackage(Transport):
    def pack(self):
        print("Упаковка для велосипеда")


class ScooterPackage(Transport):
    def pack(self):
        print("Упаковка для самоката")


class DeliveryFactory(ABC):
    @abstractmethod
    def create_transport(self):
        pass

    @abstractmethod
    def create_pack(self):
        pass


class BikeFactory(DeliveryFactory):
    def create_transport(self):
        return Bike()

    def create_pack(self):
        return BikePackage()


class ScooterFactory(DeliveryFactory):
    def create_transport(self):
        return Scooter()

    def create_pack(self):
        return ScooterPackage()