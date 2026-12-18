from .base import LogAnalyzer
from datetime import datetime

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