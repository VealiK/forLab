from abc import ABC, abstractmethod


class Delivery(ABC):
    @abstractmethod
    def delivered(self):
        pass


class Bike(Delivery):
    def delivered(self):
        print("Доставленно велосипедом")


class Scooter(Delivery):
    def delivered(self):
        print("Доставленно самокатом")


class DeliveryFactory(ABC):
    @abstractmethod
    def create_delivery(self):
        pass

    def deliver(self):
        delivery = self.create_delivery()
        delivery.delivered()


class BikeFactory(DeliveryFactory):
    def create_delivery(self):
        return Bike()


class ScooterFactory(DeliveryFactory):
    def create_delivery(self):
        return Scooter()
