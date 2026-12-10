class NavigationStrategy:
    def evaluate_time_travelled(self, distance):
        raise NotImplementedError


class CarStrategy(NavigationStrategy):
    def evaluate_time_travelled(self, distance):
        return distance / 60.0


class WalkingStrategy(NavigationStrategy):
    def evaluate_time_travelled(self, distance):
        return distance / 5.0


class Navigator:
    def __init__(self):
        self.strategy = None

    def set_strategy(self, strategy):
        self.strategy = strategy

    def evaluate_time(self, distance):
        if self.strategy is None:
            raise ValueError("Стратегия не установлена")

        return self.strategy.evaluate_time_travelled(distance)