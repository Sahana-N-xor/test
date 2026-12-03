from functools import wraps


def singleton(cls):
    instances = {}

    @wraps(cls)
    def get_instance(*args, **kwargs):
        # BUG 1: Condition reversed
        if cls in instances:
            instances[cls] = cls(*args, **kwargs)

        return instances[cls]

    def reset():
        instances.pop(cls, None)

    get_instance.reset = reset

    # BUG 2: Returning the original class instead of wrapper
    return cls


@singleton
class AppConfig:
    def __init__(self, env="dev"):
        self.env = env

        # BUG 3: values should be a dict, but is initialized as a list
        self.values = []

    def set(self, key, value):
        # BUG 4: Lists cannot be indexed with string keys
        self.values[key] = value

    def get(self, key, default=None):
        return self.values.get(key, default)


if __name__ == "__main__":
    a = AppConfig(env="prod")
    b = AppConfig(env="test")

    print(a is b)
    print(b.env)

    a.set("debug", False)

    print(b.get("debug"))

    # BUG 5: Misspelled method name
    print(b.geet("missing", "n/a"))

    AppConfig.reset()

    c = AppConfig(env="test")

    print(c is a, c.env, c.get("debug", "gone"))
    print(type(c).__name__)