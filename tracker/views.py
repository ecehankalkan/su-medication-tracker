from django.shortcuts import render, redirect
from django.contrib import messages

from facade import PharmacyFacade
from factory import NurseCreator, StudentCreator
from singleton import DatabaseManager, NotificationService
from strategy import EmailStrategy, InAppAlertStrategy, SMSStrategy

facade = PharmacyFacade()      # sunucu açık kaldıkça aynı facade (ve undo geçmişi) kullanılır

CREATORS = {"nurse": NurseCreator, "student": StudentCreator}
STRATEGIES = {"email": EmailStrategy, "inapp": InAppAlertStrategy, "sms": SMSStrategy}


def state_name(order):
    return type(order.state).__name__.replace("State", "")    # OrderedState -> "Ordered"


def all_orders():
    db = DatabaseManager.get_instance()
    return [
        {"id": order_id, "student": o.student_name, "medication": o.medication_name, "status": state_name(o)}
        for order_id, o in db.orders.items()
    ]


# ---------- Login (Factory Method) ----------
def login_view(request):
    if request.method == "POST":
        creator = CREATORS[request.POST["role"]]()
        user = creator.login(request.POST["name"])
        request.session["name"] = user.name
        request.session["role"] = user.get_role()
        return redirect("nurse" if user.get_role() == "Nurse" else "student")
    return render(request, "tracker/login.html")


def logout_view(request):
    request.session.flush()
    return redirect("login")


# ---------- Nurse ----------
def nurse_view(request):
    if request.session.get("role") != "Nurse":
        return redirect("login")
    return render(request, "tracker/nurse.html", {
        "name": request.session["name"],
        "orders": all_orders(),
        "log": NotificationService.get_instance().get_log(),
    })


def create_order(request):
    if request.method == "POST":
        strategy = STRATEGIES[request.POST["method"]]()
        facade.create_order(request.POST["student"], request.POST["medication"], strategy)
    return redirect("nurse")


def mark_arrived(request, order_id):
    if request.method == "POST":
        order = DatabaseManager.get_instance().get_order(order_id)
        before = state_name(order)
        facade.mark_arrived(order_id)
        if state_name(order) == before:      # state değişmediyse işlem reddedilmiştir
            messages.warning(request, f"Order {order_id} can't be marked as arrived while it is {before}.")
    return redirect("nurse")


def mark_picked_up(request, order_id):
    if request.method == "POST":
        order = DatabaseManager.get_instance().get_order(order_id)
        before = state_name(order)
        facade.mark_picked_up(order_id)
        if state_name(order) == before:      # state değişmediyse işlem reddedilmiştir
            messages.warning(request, f"Order {order_id} can't be marked as picked up while it is {before}.")
    return redirect("nurse")


def undo(request):
    if request.method == "POST":
        facade.undo_last()
    return redirect("nurse")


# ---------- Student ----------
def student_view(request):
    if request.session.get("role") != "Student":
        return redirect("login")
    name = request.session["name"]
    return render(request, "tracker/student.html", {
        "name": name,
        "orders": [o for o in all_orders() if o["student"] == name],
        "notifications": [e for e in NotificationService.get_instance().get_log() if e.startswith(name + ":")],
    })
