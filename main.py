import os
import sys
from log_analyzer import (
    LogAnalyzer,
    ApplicationLogAnalyzer,
    ServerLogAnalyzer
)

def main():
    application_analyzer = ApplicationLogAnalyzer.from_config({"file_path":"./sample_logs/test_application.log"})
    server_analyzer = ServerLogAnalyzer.from_config({"file_path":"./sample_logs/test_server.log"})
    application_analyzer.parse_log_file()
    server_analyzer.parse_log_file()
    application_analyzer.display_summary()
    server_analyzer.display_summary()
    pass



if __name__ == "__main__":
    main()