# Log Analyzer

## Project Overview
As an avid gamer, I frequently analyze combat logs and performance metrics to identify areas for improvement in my gameplay. This project was inspired by my interest in transforming raw data into meaningful, actionable insights.

LogParser is an extensible Python log analysis application designed to process, validate, and aggregate data from multiple log formats. Its current implementation supports application and server logs, providing severity-based analysis and summary reporting.

The long-term goal of this project is to develop a broader data analysis platform capable of integrating with external game APIs, analyzing combat performance, tracking historical statistics, and identifying opportunities for gameplay improvement.

Through incremental development, this project also serves as a practical exploration of software engineering principles, including object-oriented design, modular architecture, database integration, automated testing, REST APIs, and deployment automation.

## Features
- Support for multiple log formats:
  - Application logs
  - Server logs
- Severity-based aggregation of INFO, WARNING, and ERROR entries.
- Timestamp and log format validation.
- Detection and reporting of malformed log entries.
- Graceful handling of unsupported severity levels and missing log files.
- Line-by-line file processing to avoid loading entire log files into memory.
- Extensible architecture for supporting additional log formats.
- Installable Python package with optional development dependencies.
  
## Requirements
- Minimum Python version: 3.11+
- Git: 2.98.0+
  
## Installation
1. Clone the repository and create a virtual environment:
```
git clone https://github.com/AaronTigerLee/logParser.git
cd logParser
python -m venv .venv
```

2. Activate the virtual environment:
#### Windows (PowerShell)
`.\.venv\Scripts\Activate.ps1`
#### Windows (Command Prompt)
`.venv\Scripts\activate.bat`
#### MacOS/Linux
`source .venv/bin/activate`

3. Install the package: 
`python -m pip install -e .`


## Usage
Execute program with `python main.py`. 
  - You can specify which log files to parse by changing the configurations in `main.py`. 
Example of server log analysis:
```
Unsupported log level detected: DEBUG
Non-standard log line detected: 
INFO 2026-12-17T09:04:00 Missing brackets
Continuing execution.
Non-standard log line detected: 
[INFO] 2026-99-17T09:05:00 Invalid date
Continuing execution.

Log Analysis Summary
--------------------------
INFO:   2
WARNING:        1
ERROR:  1
```

## Supported Log Formats

### Application Logs

**Format:**

`YYYY-MM-DD HH:MM:SS SEVERITY Message`

**Example:**

`2026-12-14 09:00:00 INFO Application started`

### Server Logs

**Format:**

`[SEVERITY] YYYY-MM-DDTHH:MM:SS Message`

**Example:**

`[INFO] 2026-12-17T09:00:00 Server started`

## Project Structure
```
logParser/
├── log_analyzer/
│   ├── __init__.py
│   ├── application.py
│   ├── base.py
│   └── server.py
├── sample_logs/
│   ├── test_application.log
│   └── test_server.log
├── pyproject.toml
├── main.py
└── README.md
```

## Architecture
LogParser is designed with extensibility, separation of concerns, and maintainability in mind. The application uses an abstract base class, LogAnalyzer, to define a common interface and shared file-processing workflow. Concrete implementations, such as ApplicationLogAnalyzer and ServerLogAnalyzer, provide format-specific validation and severity extraction.

This follows the Template Method design pattern, allowing new severity-based log formats to be supported by extending the base class and implementing its required abstract methods without duplicating the core file-processing logic.

### Separation of Concerns

- `main.py` — Application orchestration and analyzer configuration.
- `base.py` — Shared file processing, severity aggregation, and summary reporting.
- `application.py` — Application-specific log validation and severity extraction.
- `server.py` — Server-specific log validation and severity extraction.
- `__init__.py` — Public package interface.

### Encapsulation and Data Integrity
Each analyzer maintains its own internal severity count dictionary. The parsing method returns a shallow copy of this dictionary to prevent callers from accidentally modifying the analyzer's internal state through the returned result.

These design decisions establish a foundation for future extensions, including additional data sources, combat performance analysis, database integration, and external APIs.

## Development Setup
Install the package alongside its optional development dependencies:
`python -m pip install -e ".[dev]"`
The development environment currently includes pytest in preparation for automated testing. Refer to pyproject.toml for the complete list of development dependencies.

## Roadmap
The long-term objective of LogParser is to evolve into a game performance analytics platform that helps players evaluate their gameplay through historical data and combat statistics.

### Completed Milestones
- [x] Core log parsing and severity aggregation
- [x] Malformed entry detection and error handling
- [x] Object-oriented architecture and polymorphism
- [x] Modular Python package structure
- [x] Project configuration and dependency management

### Planned Engineering Milestones
- [ ] Structured application logging and external configuration
- [ ] SQLite integration for persistent data storage
- [ ] Automated unit and integration testing
- [ ] REST API development using FastAPI
- [ ] Asynchronous processing and performance optimization
- [ ] Docker containerization
- [ ] CI/CD pipeline integration

### Long-Term Product Goals
- Support game-specific combat log formats
- Integrate with external game analytics APIs
- Calculate damage, healing, and other combat performance metrics
- Track historical encounter and player performance
- Identify gameplay improvement opportunities through statistical analysis
- Develop a React dashboard for interactive performance visualization

Potential game integrations include Final Fantasy XIV, World of Warcraft, and Deadlock, subject to the availability of suitable combat data and supported APIs.