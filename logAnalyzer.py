import os
from datetime import datetime
from abc import ABC, abstractmethod
from typing import Self

class LogAnalyzer(ABC):

    def __init__(self, file_path: str | os.PathLike[str]):
        self.file_path: str | os.PathLike[str] = file_path
        self._type_counts: dict[str, int] = {
            "INFO": 0,
            "WARNING": 0,
            "ERROR": 0
        }

    @classmethod
    def from_config(cls, config: dict[str, str]) -> Self:
        return cls(config["file_path"])

    @abstractmethod
    def _is_valid_log_entry(self, line: str) -> bool:
        pass

    @abstractmethod
    def _extract_severity(self, line: str) -> str:
        pass
    
    def parse_log_file(self) -> dict[str, int]:

        # Reset type counts on parse start
        for key in self._type_counts:
            self._type_counts[key] = 0

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                for line in f:
                    if not line.strip():
                        continue
                    if self._is_valid_log_entry(line):
                        try:
                            severity = self._extract_severity(line)
                            self._type_counts[severity] += 1
                        except KeyError:
                            print(f"Unsupported log level detected: {severity}")
                            continue
                    else:
                        print("Non-standard log line detected: ")
                        print(line.strip())
                        print("Continuing execution.")

        except FileNotFoundError:
            print("Log does not exist.")

        return self._type_counts.copy()

    def display_summary(self) -> None:
        print("Log Analysis Summary")
        print("--------------------------")
        for severity, count in self._type_counts.items():
            print(f"{severity}:\t{count}")

class ApplicationLogAnalyzer(LogAnalyzer):

    def _is_valid_log_entry(self, line: str) -> bool:
        # If the log can't be split into 3 or more words, the log line is malformed.
        split_line = line.split(maxsplit=3)
        if len(split_line) < 4:
            return False
        
        log_date = split_line[0]
        log_time = split_line[1]

        # Check if the log line follows standardized datetime format. 
        try:
            datetime.strptime(
                f"{log_date} {log_time}", 
                "%Y-%m-%d %H:%M:%S"
            )
            return True
        except ValueError:
            return False

    def _extract_severity(self, line: str) -> str:
        return line.split()[2]

class ServerLogAnalyzer(LogAnalyzer):
    def _is_valid_log_entry(self, line: str) -> bool:
        # Example line:
        # [INFO] 2026-12-17T09:00:00 Server started
        # Split into three subsections - Log type, Timestamp, Message
        split_line = line.split(maxsplit=2)
        if len(split_line) < 3:
            return False
        log_severity = split_line[0]
        log_datetime = split_line[1]
        if not log_severity.startswith("[") or not log_severity.endswith("]"):
            return False
        log_severity_no_brackets = log_severity.removeprefix("[").removesuffix("]")
        if "[" in log_severity_no_brackets or "]" in log_severity_no_brackets or not log_severity_no_brackets:
            return False
        try:
            datetime.strptime(
                log_datetime,
                "%Y-%m-%dT%H:%M:%S"
            )
            return True
        except ValueError:
            return False

    def _extract_severity(self, line: str) -> str:
        return line.split()[0].strip("[]")