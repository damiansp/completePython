from abc import ABC, abstractmethod


def main():
    data = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]
    ctx = Context(ConcreteStrategyA())
    print(ctx.execute(data))
    ctx.set_strategy(ConcreteStrategyB())
    print(ctx.execute(data))


class Strategy(ABC):
    @abstractmethod
    def execute(self, data):
        pass


class ConcreteStrategyA(Strategy):
    def execute(self, data):
        return sorted(data)


class ConcreteStrategyB(Strategy):
    def execute(self, data):
        return sorted(data, reverse=True)


class Context:
    def __init__(self, strategy: Strategy):
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy):
        self._strategy = strategy

    def execute(self, data):
        return self._strategy.execute(data)


if __name__ == '__main__':
    main()
