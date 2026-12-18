class Person:
    """Represent a person in the DevTrack system."""

    def __init__(self, name, email):
        """Initialize a person with a validated name and email."""
        self.name = name
        self.email = email

    @property
    def name(self):
        """Return the person's name."""
        return self._name

    @name.setter
    def name(self, value):
        """Validate and update the person's name."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")

        self._name = value.strip()

    @property
    def email(self):
        """Return the person's email address."""
        return self._email

    @email.setter
    def email(self, value):
        """Validate and update the person's email address."""
        if not isinstance(value, str):
            raise ValueError("Email must be text.")

        value = value.strip()

        if value.count("@") != 1:
            raise ValueError("Please enter a valid email address.")

        domain = value.split("@")[1]

        if not domain or "." not in domain:
            raise ValueError("Please enter a valid email address.")

        self._email = value

    def __str__(self):
        """Return a readable representation of the person."""
        return f"{self.name} ({self.email})"