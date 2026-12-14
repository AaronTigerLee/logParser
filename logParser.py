import os
import sys

def main():
    # Input is provided via argument. 
    type_counts = parse_log_file(sys.argv[1])
    print(type_counts)

def parse_log_file(
    file_path: str | os.PathLike[str]
) -> dict[str,int]:

    type_counts: dict[str,int] = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line in f:
                # If the log line is blank, ignore and continue execution.
                if line == "":
                    break
                try:
                    severity = (line.split()[2])
                    type_counts[severity] += 1
                except IndexError:
                    print("Non-standard log line detected. Continuing execution.")
                except KeyError:
                    print(f"Log line type is not INFO, WARNING, or ERROR.")
                    print("Irregular log line: ")
                    print(line)

    except FileNotFoundError:
        print("Log does not exist.")

    return type_counts

if __name__ == "__main__":
    main()