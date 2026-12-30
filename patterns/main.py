from state import MedicationOrder
from observer import StudentNotifier
from strategy import EmailStrategy, SMSStrategy
from command import NurseInvoker, MarkArrivedCommand, MarkPickedUpCommand
from factory import NurseCreator, StudentCreator
from singleton import DatabaseManager, NotificationService
from facade import PharmacyFacade

print("--- Order 1: State + Observer + Strategy (Email) ---")
order = MedicationOrder("Ecehan", "Amoxicillin")
StudentNotifier(order, EmailStrategy())   # student, order'ı observe etmeye başlar

order.mark_picked_up()   # henüz gelmedi
order.mark_arrived()     # Ordered -> Arrived, bildirim gider
order.mark_arrived()     # ikinci kez: engellenir, bildirim gitmez
order.mark_picked_up()   # Arrived -> PickedUp
order.cancel()           # alınmış order iptal edilemez

print("\n--- Order 2: strategy runtime'da değişiyor ---")
order2 = MedicationOrder("Ecehan", "Ibuprofen")
notifier2 = StudentNotifier(order2, EmailStrategy())
notifier2.set_notification_strategy(SMSStrategy())   # runtime'da değişti
order2.mark_arrived()                                # SMS ile gider

print("\n--- Order 3: Command + Undo ---")
order3 = MedicationOrder("Ecehan", "Paracetamol")
StudentNotifier(order3, EmailStrategy())
nurse = NurseInvoker()

nurse.execute_command(MarkArrivedCommand(order3))    # Arrived, bildirim gider
nurse.execute_command(MarkPickedUpCommand(order3))   # yanlışlıkla PickedUp yapıldı
nurse.undo_last()                                    # tekrar Arrived'a döner
order3.mark_picked_up()                              # Arrived'da olduğu için çalışır
nurse.undo_last()
nurse.undo_last()                                    # Nothing to undo.


print("\n--- Factory Method: login ---")
NurseCreator().login("Ayse")
StudentCreator().login("Ecehan")

print("\n--- Singleton ---")
db1 = DatabaseManager.get_instance()
db2 = DatabaseManager.get_instance()
print("Same database object:", db1 is db2)          # True

order_id = db1.add_order(MedicationOrder("Ecehan", "Vitamin D"))
print("Found via db2:", db2.get_order(order_id).medication_name)

print("Notification log:")
for entry in NotificationService.get_instance().get_log():
    print(" -", entry)


print("\n--- Facade ---")
facade = PharmacyFacade()
order_id = facade.create_order("Ecehan", "Cetirizine", EmailStrategy())
facade.mark_arrived(order_id)
facade.mark_picked_up(order_id)
facade.undo_last()