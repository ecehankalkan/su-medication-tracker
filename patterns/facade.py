from state import MedicationOrder
from observer import StudentNotifier
from command import NurseInvoker, MarkArrivedCommand, MarkPickedUpCommand
from singleton import DatabaseManager


class PharmacyFacade:
    def __init__(self):
        self.db = DatabaseManager.get_instance()
        self.invoker = NurseInvoker()

    def create_order(self, student_name, medication_name, notification_strategy):
        order = MedicationOrder(student_name, medication_name)
        StudentNotifier(order, notification_strategy)
        return self.db.add_order(order)          # order_id döner

    def mark_arrived(self, order_id):
        order = self.db.get_order(order_id)
        self.invoker.execute_command(MarkArrivedCommand(order))

    def mark_picked_up(self, order_id):
        order = self.db.get_order(order_id)
        self.invoker.execute_command(MarkPickedUpCommand(order))

    def undo_last(self):
        self.invoker.undo_last()