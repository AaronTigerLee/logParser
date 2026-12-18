from log_analyzer import (
    LogAnalyzer,
    ApplicationLogAnalyzer,
    ServerLogAnalyzer
)

def main() -> None:
    application_analyzer = ApplicationLogAnalyzer.from_config({"file_path":"./sample_logs/test_application.log"})
    server_analyzer = ServerLogAnalyzer.from_config({"file_path":"./sample_logs/test_server.log"})
    analyzers: list[LogAnalyzer] = [
        application_analyzer,
        server_analyzer
    ]

    for analyzer in analyzers:
        analyzer.parse_log_file()
        analyzer.display_summary()

if __name__ == "__main__":
    main()