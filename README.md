# SU Medication Tracker

This is my term project for CS442 Software Design Patterns at Sabancı University. It is a small web app for a campus health center. A nurse creates a medication order for a student, and when the medication arrives at the health center, the student gets a notification. Then the nurse marks it as picked up when the student takes it.

Ecehan Kalkan (22628)

## What it does

- Login as a nurse or as a student. There is no password, you only type a name and pick a role.
- The nurse can create an order, mark it as arrived or picked up, and undo the last action.
- An order goes Ordered -> Arrived -> PickedUp. If the nurse tries something that does not make sense for the current status, for example picking up a medication that has not arrived, it is rejected and the status stays the same.
- When an order is marked as arrived, the student is notified once. The nurse chooses how: email, in-app alert or SMS.
- The student sees their own orders and the notifications they got.
- The nurse page also has a log of every notification that was sent.

## How to run

You need Python 3 and Django 5.0.

```bash
pip install "django>=5.0,<5.1"
python3 manage.py migrate
python3 manage.py runserver
```

Then open http://127.0.0.1:8000 in the browser. The migrate step is only needed the first time, because Django uses a small SQLite file to keep the login session.

To try it, log in as a nurse, create an order for a student name (for example "Ecehan") and mark it as arrived. Then log out and log in as a student with the same name.

There is also a console version that runs every pattern without the web part. I used it to test the patterns before I built the interface:

```bash
cd patterns
python3 main.py
```

## Design patterns

The pattern classes are in the `patterns` folder and do not depend on Django. The Django part only calls them.

| Pattern | Category | Where | What it does here |
|---|---|---|---|
| Factory Method | Creational | `factory.py` | `UserCreator.login()` calls `create_user()`, and `NurseCreator` / `StudentCreator` decide which user object is created. |
| Singleton | Creational | `singleton.py` | `DatabaseManager` keeps all orders and `NotificationService` keeps the notification log. There is only one of each, reached with `get_instance()`. |
| State | Behavioral | `state.py` | `MedicationOrder` passes every action to its current state object (`OrderedState`, `ArrivedState`, `PickedUpState`, `CancelledState`). Each state decides what is allowed. |
| Observer | Behavioral | `observer.py` | `MedicationOrder` is the subject and `StudentNotifier` is the observer. It is notified only when the order goes from Ordered to Arrived. |
| Strategy | Behavioral | `strategy.py` | `StudentNotifier` sends the message through a `NotificationStrategy` (email, in-app or SMS), and the strategy can be changed at runtime. |
| Command | Behavioral | `command.py` | Mark arrived and mark picked up are command objects with `execute()` and `undo()`. `NurseInvoker` runs them and keeps a history, so the last action can be undone. |
| Facade | Structural | `facade.py` | `PharmacyFacade` gives one simple interface (`create_order`, `mark_arrived`, `mark_picked_up`, `undo_last`) so the Django views do not deal with commands, states and the database directly. |
| MVC | Architectural | `tracker/` | The pattern classes are the model, the HTML templates are the view, and the functions in `tracker/views.py` are the controller. Django calls these functions "views", but they do the controller's job. |

## Folder structure

```
patterns/    pattern classes and the console test (main.py)
tracker/     Django app: views.py, urls.py and the HTML templates
config/      Django settings and main urls
manage.py
```

## Limitations

- Orders are kept in memory inside `DatabaseManager`, so they are lost when the server stops.
- Emails are not really sent. Every notification, including email, is printed to the terminal where the server runs.
- When an action is rejected, the message is printed to the terminal and not shown on the page.
- Undo changes the order status back, but a notification that was already sent stays in the log, because in real life it cannot be taken back.
