from abc import ABC, abstractmethod
from singleton import NotificationService

class Subject(ABC):

    @abstractmethod
    def register_observer(self, observer):
        pass

    @abstractmethod
    def remove_observer(self, observer):
        pass

    @abstractmethod
    def notify_observers(self):
        pass


class Observer(ABC):

    @abstractmethod
    def update(self, student_name, medication_name):
        pass


class StudentNotifier(Observer):
    def __init__(self, order, notification_strategy):
        self.order = order
        self.notification_strategy = notification_strategy
        order.register_observer(self)    # CurrentConditionsDisplay gibi kendini kaydeder

    def set_notification_strategy(self, notification_strategy):   # setFlyBehavior gibi
        self.notification_strategy = notification_strategy


    def update(self, student_name, medication_name):
        message = f"Your {medication_name} is ready for pickup."
        self.notification_strategy.send(student_name, message)
        NotificationService.get_instance().add_log(student_name, message)   # yeni satır