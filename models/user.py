from flask_login import UserMixin


class User(UserMixin):
    def __init__(self, data):
        self.data = data
        self.id = str(data["_id"])
        self.name = data.get("name", "")
        self.email = data.get("email", "")
        self.phone = data.get("phone", "")
        self.role = data.get("role", "citizen")

    def get_id(self):
        return str(self.id)

    @property
    def is_admin(self):
        return self.role == "admin"