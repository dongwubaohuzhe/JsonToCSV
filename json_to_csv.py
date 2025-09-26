#!/usr/bin/env python3
"""
JSON to CSV Converter

This script converts JSON data (list of objects) to CSV format.
Supports both file input/output and command-line usage.
"""

import json
import csv
import argparse
import sys
from typing import List, Dict, Any
import pandas as pd


def json_list_to_csv_pandas(json_data: List[Dict[str, Any]], output_file: str = None) -> str:
    """
    Convert JSON list to CSV using pandas for better handling of complex data.
    
    Args:
        json_data: List of dictionaries representing JSON objects
        output_file: Optional output file path. If None, returns CSV as string.
    
    Returns:
        CSV string if output_file is None, otherwise None
    """
    if not json_data:
        raise ValueError("JSON data is empty")
    
    # Convert to pandas DataFrame
    df = pd.DataFrame(json_data)
    
    if output_file:
        df.to_csv(output_file, index=False)
        return None
    else:
        return df.to_csv(index=False)


def json_list_to_csv_native(json_data: List[Dict[str, Any]], output_file: str = None) -> str:
    """
    Convert JSON list to CSV using native Python csv module.
    
    Args:
        json_data: List of dictionaries representing JSON objects
        output_file: Optional output file path. If None, returns CSV as string.
    
    Returns:
        CSV string if output_file is None, otherwise None
    """
    if not json_data:
        raise ValueError("JSON data is empty")
    
    # Get all unique keys from all dictionaries to create headers
    headers = set()
    for item in json_data:
        headers.update(item.keys())
    headers = sorted(list(headers))
    
    # Prepare output
    if output_file:
        with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=headers)
            writer.writeheader()
            writer.writerows(json_data)
        return None
    else:
        import io
        output = io.StringIO()
        writer = csv.DictWriter(output, fieldnames=headers)
        writer.writeheader()
        writer.writerows(json_data)
        return output.getvalue()


def load_json_from_file(file_path: str) -> List[Dict[str, Any]]:
    """
    Load JSON data from a file.
    
    Args:
        file_path: Path to the JSON file
    
    Returns:
        List of dictionaries
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        if isinstance(data, list):
            return data
        elif isinstance(data, dict):
            # If it's a single object, wrap it in a list
            return [data]
        else:
            raise ValueError("JSON data must be a list of objects or a single object")
    
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON format: {e}")


def main():
    """Main function to handle command-line arguments and execute conversion."""
    parser = argparse.ArgumentParser(
        description="Convert JSON data to CSV format",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert JSON file to CSV file
  python json_to_csv.py -i data.json -o output.csv
  
  # Convert JSON file to CSV and print to stdout
  python json_to_csv.py -i data.json
  
  # Use native Python csv module instead of pandas
  python json_to_csv.py -i data.json -o output.csv --native
  
  # Read JSON from stdin and output to file
  echo '[{"name": "John", "age": 30}]' | python json_to_csv.py -o output.csv
        """
    )
    
    parser.add_argument(
        '-i', '--input',
        type=str,
        help='Input JSON file path (if not provided, reads from stdin)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Output CSV file path (if not provided, prints to stdout)'
    )
    
    parser.add_argument(
        '--native',
        action='store_true',
        help='Use native Python csv module instead of pandas'
    )
    
    args = parser.parse_args()
    
    try:
        # Load JSON data
        if args.input:
            json_data = load_json_from_file(args.input)
        else:
            # Read from stdin
            stdin_data = sys.stdin.read()
            if not stdin_data.strip():
                raise ValueError("No input data provided")
            json_data = json.loads(stdin_data)
            
            if isinstance(json_data, dict):
                json_data = [json_data]
            elif not isinstance(json_data, list):
                raise ValueError("JSON data must be a list of objects or a single object")
        
        # Convert to CSV
        if args.native:
            result = json_list_to_csv_native(json_data, args.output)
        else:
            result = json_list_to_csv_pandas(json_data, args.output)
        
        # Output result
        if result is not None:
            print(result, end='')
        else:
            print(f"CSV data successfully written to {args.output}")
    
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
