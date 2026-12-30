class DatabaseManager:
    _unique_instance = None             # Java: private static DatabaseManager uniqueInstance;

    @staticmethod
    def get_instance():                 # Java: public static DatabaseManager getInstance()
        if DatabaseManager._unique_instance is None:
            DatabaseManager._unique_instance = DatabaseManager()
        return DatabaseManager._unique_instance

    def __init__(self):
        self.orders = {}
        self.next_id = 1

    def add_order(self, order):
        order_id = self.next_id
        self.orders[order_id] = order
        self.next_id += 1
        return order_id

    def get_order(self, order_id):
        return self.orders.get(order_id)


class NotificationService:
    _unique_instance = None

    @staticmethod
    def get_instance():
        if NotificationService._unique_instance is None:
            NotificationService._unique_instance = NotificationService()
        return NotificationService._unique_instance

    def __init__(self):
        self.log = []

    def add_log(self, student_name, message):
        self.log.append(f"{student_name}: {message}")

    def get_log(self):
        return self.log