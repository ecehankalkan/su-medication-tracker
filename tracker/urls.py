from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("nurse/", views.nurse_view, name="nurse"),
    path("nurse/create/", views.create_order, name="create_order"),
    path("nurse/<int:order_id>/arrived/", views.mark_arrived, name="mark_arrived"),
    path("nurse/<int:order_id>/picked-up/", views.mark_picked_up, name="mark_picked_up"),
    path("nurse/undo/", views.undo, name="undo"),
    path("student/", views.student_view, name="student"),
]
