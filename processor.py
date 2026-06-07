import json
import csv
import gzip
import sys

def process_and_compress(input_file, output_file):
    data = []
    min_v, max_v = float('inf'), float('-inf')

    try:
        with open(input_file, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2:
                    try:
                        t, v = float(row[0]), float(row[1])
                        data.append({"t": t, "v": v})
                        if v < min_v: min_v = v
                        if v > max_v: max_v = v
                    except ValueError:
                        continue

        if not data:
            print("Error: No valid data found in input file.")
            return

        result = {
            "summary": {
                "min_voltage": min_v,
                "max_voltage": max_v,
                "count": len(data)
            },
            "samples": data
        }

        with gzip.open(output_file + '.gz', 'wt', encoding='UTF-8') as f:
            json.dump(result, f)
        
        print(f"Success! Compressed data saved to {output_file}.gz")

    except FileNotFoundError:
        print("Error: Input file not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) == 3:
        process_and_compress(sys.argv[1], sys.argv[2])
    else:
        print("Usage: python processor.py <input_file.csv> <output_file_name>")
