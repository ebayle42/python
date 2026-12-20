from abc import ABC, abstractmethod
import typing
from typing import Any

class DataStream():
    def __init__(self) -> None:
        self.processor: list[DataProcessor] = []
        self._proc_counter: int

    def register_processor(self, proc: DataProcessor) -> None:
        if proc is DataProcessor:
            self.processor.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for element in stream:
            pass

    def print_processor_stats(self) -> None:
        print(f"{self._proc_counter()}")

class DataProcessor(ABC):
    def __init__(self) -> None:
        self._counter: int = 0
        self.data: list[tuple[int, str]] = []


    name: str

    def return_counter(self) -> int:
        return self._counter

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
    name:str = "Numeric Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            for element in data:
                if not isinstance(element, (int, float)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if self.validate(data):
            if not isinstance(data, list):
                self.data.append((self._counter, str(data)))
                self._counter += 1
            else:
                for element in data:
                    self.data.append((self._counter, str(element)))
                    self._counter += 1
        else:
            raise ValueError("Improper numeric data")


class TextProcessor(DataProcessor):
    name: str = "Text Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, (str)):
            return True
        if isinstance(data, list):
            for element in data:
                if not isinstance(element, (str)):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if self.validate(data):
            if not isinstance(data, list):
                self.data.append((self._counter, data))
                self._counter += 1
            else:
                for element in data:
                    self.data.append((self._counter, element))
                    self._counter += 1
        else:
            raise ValueError("Improper text data")


class LogProcessor(DataProcessor):
    name: str = "Log Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, (dict)):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
            return True
        if isinstance(data, list):
            for e in data:
                if not isinstance(e, (dict)):
                    return False
                for key, value in e.items():
                    if not isinstance(key, str) or not isinstance(value, str):
                        return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if self.validate(data):
            if not isinstance(data, list):
                msg = f"{data['log_level']}: {data['log_message']}"
                self.data.append((self._counter, msg))
                self._counter += 1
            else:
                for element in data:
                    msg = f"{element['log_level']}: {element['log_message']}"
                    self.data.append((self._counter, msg))
                    self._counter += 1
        else:
            raise ValueError("Improper log data")


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    p1 = NumericProcessor()
    print(f" Trying to validate input '42': {p1.validate(42)}")
    print(f" Trying to validate input 'Hello': {p1.validate("Hello")}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        p1.ingest("foo")  # type: ignore[arg-type]
    except ValueError as error:
        print(f" Got exception: {error}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    p1.ingest(numbers)
    print(f" Processing data: {numbers}")
    print(" Extracting 3 values...")
    for _ in range(0, 3):
        index, value = p1.output()
        print(f" Numeric value {index}: {value}")
    print("\nTesting Text Processor...")
    t1 = TextProcessor()
    print(f" Trying to validate input '42': {t1.validate(42)}")
    texts: list[str] = ['Hello', 'Nexus', 'World']
    t1.ingest(texts)
    print(f" Processing data: {texts}")
    print(" Extracting 1 value...")
    for _ in range(0, 1):
        index, value = t1.output()
        print(f" Text value {index}: {value}")
    print("\nTesting Log Processor...")
    l1 = LogProcessor()
    print(f" Trying to validate input 'Hello': {l1.validate("Hello")}")
    logs: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'},
    ]
    print(f" Processing data: {logs}")
    print(f" Extracting {len(logs)} values...")
    l1.ingest(logs)
    for _ in logs:
        index, text = l1.output()
        print(f" Log entry {index}: {text}")


if __name__ == "__main__":
    main()
