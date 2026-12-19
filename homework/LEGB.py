message = "global"

def outer():
    message = "enclosing"

    def inner():
        nonlocal message
        message = "changed"
        return message

    return inner()

print(outer())
print(message)
