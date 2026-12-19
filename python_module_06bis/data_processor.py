from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self, rank: int, data: list[tuple[int, str]]):
        self.rank = rank
        self.data = data

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self.data) == 0:
            raise ValueError("Error: empty list of data")
        return self.data.pop(0)


class NumericProcessor(DataProcessor):
    def __init__(self, rank, data):
        super().__init__(rank, data)

    def validate(self, data):
        return isinstance(data, (int, float))

    def ingest(self, data):
        if self.validate() is True:
            self.data.append(data)
        else:
            raise ValueError("Error: Wrong datatype")


class TextProcessor(DataProcessor):
    def __init__(self, rank, data):
        super().__init__(rank, data)

    def validate(self, data):
        return isinstance(data, (str))

    def ingest(self, data):
        if self.validate() is True:
            self.data.append(data)
        else:
            raise ValueError("Error: Wrong datatype")


class LogProcessor(DataProcessor):
    def __init__(self, rank, data):
        super().__init__(rank, data)

    def validate(self, data):
        return isinstance(data, (dict))

    def ingest(self, data):
        if self.validate() is True:
            self.rank += 1
            self.data.append(self.rank, data)
        else:
            raise ValueError("Error: Wrong datatype")


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")


if __name__ == "__main__":
    main()
