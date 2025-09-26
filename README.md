# JSON to CSV Converter

A Python utility that converts JSON data (list of objects) to CSV format. Supports both file input/output and command-line usage with pandas or native Python csv module.

## Features

- Convert JSON lists to CSV format
- Support for both file input/output and stdin/stdout
- Two conversion methods: pandas (default) or native Python csv
- Handles nested JSON objects (flattened by pandas)
- Automatic header detection from JSON keys
- Command-line interface with flexible options

## Setup

### 1. Clone or download the project

```bash
cd /path/to/JsonToCSV
```

### 2. Create and activate virtual environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

```bash
# Convert JSON file to CSV file
python json_to_csv.py -i data.json -o output.csv

# Convert JSON file to CSV and print to stdout
python json_to_csv.py -i data.json

# Use native Python csv module instead of pandas
python json_to_csv.py -i data.json -o output.csv --native

# Read JSON from stdin and output to file
echo '[{"name": "John", "age": 30}]' | python json_to_csv.py -o output.csv

# Read JSON from stdin and print to stdout
echo '[{"name": "John", "age": 30}, {"name": "Jane", "age": 25}]' | python json_to_csv.py
```

### Python Module Usage

```python
from json_to_csv import json_list_to_csv_pandas, json_list_to_csv_native

# Sample data
data = [
    {"name": "John", "age": 30, "city": "New York"},
    {"name": "Jane", "age": 25, "city": "Los Angeles"},
    {"name": "Bob", "age": 35, "city": "Chicago", "country": "USA"}
]

# Using pandas (recommended for complex data)
csv_string = json_list_to_csv_pandas(data)
print(csv_string)

# Save to file
json_list_to_csv_pandas(data, "output.csv")

# Using native Python csv module
csv_string = json_list_to_csv_native(data)
print(csv_string)
```

## Input Format

The JSON input should be:
- A list of objects (dictionaries)
- A single object (will be converted to a list with one item)

### Valid JSON Examples

```json
[
  {"name": "John", "age": 30, "city": "New York"},
  {"name": "Jane", "age": 25, "city": "Los Angeles"}
]
```

```json
{"name": "John", "age": 30, "city": "New York"}
```

## Output Format

The output will be a standard CSV with:
- Headers derived from all unique keys in the JSON objects
- Missing values left empty
- Data properly escaped for CSV format

### Example Output

```csv
age,city,country,name
30,New York,,John
25,Los Angeles,,Jane
35,Chicago,USA,Bob
```

## Dependencies

- `pandas>=2.1.3` - For robust data handling and CSV conversion
- `argparse` - For command-line argument parsing (built-in)

## Error Handling

The script handles various error conditions:
- Invalid JSON format
- Empty input data
- File not found errors
- Invalid data types

## Conversion Methods

### Pandas Method (Default)
- Better handling of complex nested data
- Automatic data type inference
- More robust CSV output formatting
- Handles mixed data types well

### Native Python CSV Method
- Lighter weight, no external dependencies beyond pandas
- Direct control over CSV formatting
- Good for simple, flat JSON structures

## License

This project is open source and available under the MIT License.
