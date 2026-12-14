# [x] Create function called parse_log_file() and main().
# [x] Accept file path and create dicitonary with log type counts.
# [ ] main() should execute and show results.
# [x] Use typehints.
# [ ] Handle missing files and malformed entries.
# [ ] Empty files return 0 counts.
# No external libraries.
# Application should not crash for malformed entries. Continue processing the rest of the log.

from pathlib import Path
import os

def main():
    print("Hello World!")
    typeCounts = parse_log_file("./application2.log")
    print(typeCounts)

def parse_log_file(file_path: str | os.PathLike) -> dict:
    typeCounts: dict = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }
    with open(file_path, "r", encoding="utf-8") as f:
        try:
            generator = (line.split()[2] for line in f)
            for word in generator:
                try:
                    typeCounts[word] += 1
                except IndexError:
                    print("Skipping non-standard line.")
        except:
            print("Cannot parse.")
            
    return typeCounts

if __name__ == "__main__":
    main()