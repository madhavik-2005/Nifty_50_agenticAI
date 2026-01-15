class BaseAgent:
    def __init__(self, name):
        self.name = name

    def step(self, *args, **kwargs):
        raise NotImplementedError
