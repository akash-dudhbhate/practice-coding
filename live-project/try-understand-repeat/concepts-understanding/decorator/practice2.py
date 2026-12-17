def loud(func):
    def wrapper(msg):
        return func(msg).upper()
    return wrapper

@loud
def greet(name):
    return f"hi {name}"

print(greet("akash"))

def add_stars(func:object):
    def decorator(msg:str)->str:
        return f"**{func(msg)}**"
    return decorator

@add_stars
def add_stars(msg:str)->str:
    return msg

print(add_stars("start performer"))


# Q3 — The bug hunt. This decorator is broken — find why before you run it:

# def once(func):
#     def wrapper(msg):
#         return func(msg) + "!"
#     return wrapper()
# You've personally made this exact bug today. Name it.

# Q4 — @log_calls — the real-world shape. Decorator that prints calling <func_name> then returns the result — but it must work on add(2,3), greet("x"), AND now() — three different signatures. This forces *args, **kwargs into the inner function. That single trick is what makes a decorator reusable on any function — it's the pattern every real decorator uses.

# Q5 — @counter — closure as memory. Decorator that counts how many times the wrapped function was called: hello() three times → prints call #1, call #2, call #3. The count lives in the outer function's scope — look up nonlocal when your counter won't increment. Afterwards: why couldn't the counter be a parameter of wrapper?

# Q6 — @repeat(n) — the boss level. A decorator with an argument: @repeat(3) runs the function 3 times, returns the last result. This needs three nested functions — outer grabs n, middle grabs func, inner grabs the call args. Map each level to its moment: decorator-arg time / wrap time / call time.

# Then — plot twist — open your own try/fakeapi/__init__.py:

# def get(self, path):
#     def decorator(func):
#         self.routes.append(("GET", path, func))
#         return func
#     return decorator
# @app.get("/ping") is a three-level decorator — you already built one without knowing it. get(path) captures the path (decorator-arg time), returns decorator which captures func (wrap time), and the function stays callable for later. Same skeleton as @repeat(3).