from app.models import AuditLog


def add_audit(db, action, details, user=None, username=""):
    entry = AuditLog(action=action, details=details)
    if user is not None:
        entry.user_id = user.id
        entry.username = user.username
    else:
        entry.username = username[:50]
    db.add(entry)


def vehicle_details(vehicle):
    text = "stock=" + vehicle.stock_number
    text = text + ", chassis=" + vehicle.chassis_number
    text = text + ", make=" + vehicle.make
    text = text + ", model=" + vehicle.model
    text = text + ", year=" + str(vehicle.year)
    text = text + ", price=" + vehicle.price_text()
    text = text + ", status=" + vehicle.status
    text = text + ", yard_id=" + str(vehicle.yard_id)
    text = text + ", client_id=" + str(vehicle.client_id)
    return text


def client_details(client):
    return "name=" + client.name + ", email=" + client.email + ", country=" + client.country


def yard_details(yard):
    return "name=" + yard.name + ", location=" + yard.location
