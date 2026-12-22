from abc import ABC, abstractmethod
from typing import Any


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


class DataStream():
    def __init__(self) -> None:
        self.processor: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if isinstance(proc, DataProcessor):
            self.processor.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            handled = False
            for proc in self.processor:
                if proc.validate(element):
                    proc.ingest(element)
                    handled = True
                    break
            if not handled:
                print(f"DataStream error - "
                      f"Can't process element in stream: {element}")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self.processor) == 0:
            print("No processor found, no data\n")
        for proc in self.processor:
            print(f"{proc.name}: total {proc.return_counter()} "
                  f"items processed, remaining {len(proc.data)}"
                  f" on processor")


class NumericProcessor(DataProcessor):
    name: str = "Numeric Processor"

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
    print("=== Code Nexus - Data Stream ===\n")
    s1 = DataStream()
    num = NumericProcessor()
    txt = TextProcessor()
    log = LogProcessor()
    print("Initialize Data Stream...")
    s1.print_processors_stats()
    print("Registering Numeric Processor\n")
    list_processor = [
        'Hello world',
        [3.14, -1, 2.71],
        [
            {
                'log_level': 'WARNING',
                'log_message': 'Telnet access! Use ssh instead',
            },
            {
                'log_level': 'INFO',
                'log_message': 'User wil is connected',
            },
        ],
        42,
        ['Hi', 'five'],
    ]
    s1.register_processor(num)
    print(f"Send first batch of data on stream: {list_processor}")
    s1.process_stream(list_processor)
    s1.print_processors_stats()
    print("\nRegistering other data processors")
    print("Send the same batch again")
    s1.register_processor(txt)
    s1.register_processor(log)
    s1.process_stream(list_processor)
    s1.print_processors_stats()
    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    for _ in range(0, 3):
        num.output()
    for _ in range(0, 2):
        txt.output()
    log.output()
    s1.print_processors_stats()


if __name__ == "__main__":
    main()
