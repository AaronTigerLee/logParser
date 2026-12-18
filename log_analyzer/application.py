from .base import LogAnalyzer
from datetime import datetime

class ApplicationLogAnalyzer(LogAnalyzer):

    def _is_valid_log_entry(self, line: str) -> bool:
        # If the log can't be split into 4 or more words, the log line is malformed.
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