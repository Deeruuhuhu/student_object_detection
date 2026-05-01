import bcrypt
from database import add_user, get_user


# HASH PASSWORD
def hash_password(password):
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )


# VERIFY PASSWORD
def verify_password(password, hashed_password):
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed_password
    )


# REGISTER NEW USER
def register_user(username, password):
    hashed = hash_password(password)
    return add_user(username, hashed)


# LOGIN USER
def login_user(username, password):
    user = get_user(username)

    if user:
        stored_password = user[2]

        if verify_password(password, stored_password):
            return True

    return False
