from abc import ABC, abstractmethod


# ---------- Product ----------
class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_role(self):
        pass

    @abstractmethod
    def get_dashboard(self):
        pass


class Nurse(User):
    def get_role(self):
        return "Nurse"

    def get_dashboard(self):
        return "Nurse dashboard: manage medication orders."


class Student(User):
    def get_role(self):
        return "Student"

    def get_dashboard(self):
        return "Student dashboard: see your orders and notifications."


# ---------- Creator ----------
class UserCreator(ABC):

    def login(self, name):              # orderPizza() gibi
        user = self.create_user(name)   # hangi user oluşacağına subclass karar verir
        print(f"{user.name} logged in as {user.get_role()}.")
        print(user.get_dashboard())
        return user

    @abstractmethod
    def create_user(self, name):        # createPizza() gibi (factory method)
        pass


# ---------- Concrete Creators ----------
class NurseCreator(UserCreator):
    def create_user(self, name):
        return Nurse(name)


class StudentCreator(UserCreator):
    def create_user(self, name):
        return Student(name)