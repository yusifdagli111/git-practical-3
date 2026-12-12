def greet(name):
    if not name.strip():
        return "Hello, Guest!"
    return f"Hello, {name}!"

print(greet("Student"))
