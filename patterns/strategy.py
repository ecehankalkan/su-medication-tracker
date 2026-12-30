from abc import ABC, abstractmethod


class NotificationStrategy(ABC):

    @abstractmethod
    def send(self, student_name, message):
        pass


class EmailStrategy(NotificationStrategy):
    def send(self, student_name, message):
        print(f"[Email to {student_name}] {message}")


class InAppAlertStrategy(NotificationStrategy):
    def send(self, student_name, message):
        print(f"[In-App Alert for {student_name}] {message}")


class SMSStrategy(NotificationStrategy):
    def send(self, student_name, message):
        print(f"[SMS (simulated) to {student_name}] {message}")
