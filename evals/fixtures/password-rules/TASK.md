# USR-3: Password rules

1. `is_valid` rejects passwords with fewer than 12 characters.
2. `is_valid` rejects passwords that contain the user name, ignoring case.
3. `is_valid` rejects passwords that appear in a list of common passwords.
