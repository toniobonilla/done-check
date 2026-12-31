def is_valid(password, username):
    """Tell whether `password` can be used by `username`."""
    return username.lower() not in password.lower()
