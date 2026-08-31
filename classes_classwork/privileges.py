from user import User


class Privileges:
    """Represent administrator privileges."""

    def __init__(self):
        """Initialize the privileges."""
        self.privileges = [
            "can add post",
            "can delete post",
            "can ban user"
        ]

    def show_privileges(self):
        """Display administrator privileges."""
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin(User):
    """Represent an administrator."""

    def __init__(self, first_name, last_name, age, gender, email, phone_number):
        """Initialize the administrator."""
        super().__init__(first_name, last_name, age, gender, email, phone_number)
        self.privileges = Privileges()
