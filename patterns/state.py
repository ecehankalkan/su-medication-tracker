from abc import ABC, abstractmethod
from observer import Subject


# ---------- State interface ----------
class OrderState(ABC):

    @abstractmethod
    def mark_arrived(self):
        pass

    @abstractmethod
    def mark_picked_up(self):
        pass

    @abstractmethod
    def cancel(self):
        pass


# ---------- Concrete States ----------
class OrderedState(OrderState):
    def __init__(self, order):
        self.order = order

    def mark_arrived(self):
        print("Medication arrived at the health center.")
        self.order.set_state(self.order.get_arrived_state())
        self.order.notify_observers()

    def mark_picked_up(self):
        print("Medication has not arrived yet, it can't be picked up.")

    def cancel(self):
        print("Order cancelled.")
        self.order.set_state(self.order.get_cancelled_state())


class ArrivedState(OrderState):
    def __init__(self, order):
        self.order = order

    def mark_arrived(self):
        print("Medication is already marked as arrived.")

    def mark_picked_up(self):
        print("Medication picked up by the student.")
        self.order.set_state(self.order.get_picked_up_state())

    def cancel(self):
        print("Order cancelled.")
        self.order.set_state(self.order.get_cancelled_state())


class PickedUpState(OrderState):
    def __init__(self, order):
        self.order = order

    def mark_arrived(self):
        print("Medication is already picked up.")

    def mark_picked_up(self):
        print("Medication is already picked up.")

    def cancel(self):
        print("A picked up order can't be cancelled.")


class CancelledState(OrderState):
    def __init__(self, order):
        self.order = order

    def mark_arrived(self):
        print("This order was cancelled.")

    def mark_picked_up(self):
        print("This order was cancelled.")

    def cancel(self):
        print("This order is already cancelled.")


# ---------- Context ----------
class MedicationOrder(Subject):
    def __init__(self, student_name, medication_name):
        self.student_name = student_name
        self.medication_name = medication_name

        self.ordered_state = OrderedState(self)
        self.arrived_state = ArrivedState(self)
        self.picked_up_state = PickedUpState(self)
        self.cancelled_state = CancelledState(self)

        self.state = self.ordered_state      # başlangıç state'i

        self.observers = []

    # ---------- Subject metodları ----------
    def register_observer(self, observer):
        self.observers.append(observer)

    def remove_observer(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)

    def notify_observers(self):
        for observer in self.observers:
            observer.update(self.student_name, self.medication_name)

    # ---------- State metodları ----------
    def set_state(self, state):
        self.state = state

    def get_ordered_state(self):
        return self.ordered_state

    def get_arrived_state(self):
        return self.arrived_state

    def get_picked_up_state(self):
        return self.picked_up_state

    def get_cancelled_state(self):
        return self.cancelled_state

    # Client bu metodları çağırır, iş state'e devredilir
    def mark_arrived(self):
        self.state.mark_arrived()

    def mark_picked_up(self):
        self.state.mark_picked_up()

    def cancel(self):
        self.state.cancel()
