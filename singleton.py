class Singleton:
    example = None

    def __new__(cls):
        if cls.example is None:
            cls.example = super().__new__(cls)

        return cls.example
