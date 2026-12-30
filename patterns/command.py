from abc import ABC, abstractmethod


# ---------- Command interface ----------
class Command(ABC):

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def undo(self):
        pass


# ---------- Concrete Commands ----------
class MarkArrivedCommand(Command):
    def __init__(self, order):
        self.order = order              # receiver
        self.previous_state = None

    def execute(self):
        self.previous_state = self.order.state    # geri almak için sakla
        self.order.mark_arrived()
        return self.order.state != self.previous_state    # state değişti mi?

    def undo(self):
        self.order.set_state(self.previous_state)
        print("Undo: 'mark arrived' reverted.")


class MarkPickedUpCommand(Command):
    def __init__(self, order):
        self.order = order
        self.previous_state = None

    def execute(self):
        self.previous_state = self.order.state
        self.order.mark_picked_up()
        return self.order.state != self.previous_state    # state değişti mi?

    def undo(self):
        self.order.set_state(self.previous_state)
        print("Undo: 'mark picked up' reverted.")


# ---------- Invoker ----------
class NurseInvoker:
    def __init__(self):
        self.history = []               # history stack

    def execute_command(self, command):
        if command.execute():               # sadece başarılı işlemler
            self.history.append(command)    # geçmişe eklenir

    def undo_last(self):
        if len(self.history) == 0:
            print("Nothing to undo.")
            return
        command = self.history.pop()
        command.undo()
