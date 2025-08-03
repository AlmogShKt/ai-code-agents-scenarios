"""
ORIGINAL MESSY CODE - File Processing Function
This represents typical "legacy" code that's hard to understand and maintain.

The function processes files in a directory but the logic is convoluted,
undocumented, and inefficient.
"""

import os
import json


def process_files_complex(dir_path):
    # What does this function even do? No documentation!
    results = {}
    errors = []

    if not os.path.exists(dir_path):
        return None

    files = os.listdir(dir_path)

    for f in files:
        fp = os.path.join(dir_path, f)

        if os.path.isfile(fp):
            # Nested conditions make this hard to follow
            if f.endswith(".txt"):
                try:
                    with open(fp, "r") as file:
                        content = file.read()
                        lines = content.split("\n")
                        # Complex processing logic buried in nested loops
                        line_data = []
                        for i in range(len(lines)):
                            if lines[i].strip():
                                words = lines[i].split()
                                word_counts = {}
                                for w in words:
                                    if w in word_counts:
                                        word_counts[w] = word_counts[w] + 1
                                    else:
                                        word_counts[w] = 1
                                line_info = {
                                    "line_num": i + 1,
                                    "word_count": len(words),
                                    "char_count": len(lines[i]),
                                    "words": word_counts,
                                }
                                line_data.append(line_info)

                        file_info = {
                            "type": "text",
                            "total_lines": len(lines),
                            "non_empty_lines": len(line_data),
                            "lines": line_data,
                        }
                        results[f] = file_info
                except:
                    errors.append(f"Error processing {f}")

            elif f.endswith(".csv"):
                try:
                    with open(fp, "r") as file:
                        content = file.read()
                        lines = content.split("\n")
                        # More complex logic for CSV files
                        csv_data = []
                        headers = None
                        for i in range(len(lines)):
                            if lines[i].strip():
                                if i == 0:
                                    headers = lines[i].split(",")
                                    header_info = []
                                    for h in headers:
                                        header_info.append(h.strip())
                                    headers = header_info
                                else:
                                    row_data = lines[i].split(",")
                                    row_info = {}
                                    for j in range(len(row_data)):
                                        if j < len(headers):
                                            row_info[headers[j]] = row_data[j].strip()
                                    csv_data.append(row_info)

                        file_info = {
                            "type": "csv",
                            "headers": headers,
                            "row_count": len(csv_data),
                            "data": csv_data,
                        }
                        results[f] = file_info
                except:
                    errors.append(f"Error processing CSV {f}")

            elif f.endswith(".json"):
                try:
                    with open(fp, "r") as file:
                        content = file.read()
                        # Inefficient JSON processing
                        try:
                            data = json.loads(content)

                            # Complex analysis of JSON structure
                            def analyze_json(obj, depth=0):
                                analysis = {"depth": depth}
                                if isinstance(obj, dict):
                                    analysis["type"] = "object"
                                    analysis["key_count"] = len(obj.keys())
                                    analysis["keys"] = list(obj.keys())
                                    nested = {}
                                    for k, v in obj.items():
                                        nested[k] = analyze_json(v, depth + 1)
                                    analysis["nested"] = nested
                                elif isinstance(obj, list):
                                    analysis["type"] = "array"
                                    analysis["length"] = len(obj)
                                    if len(obj) > 0:
                                        analysis["first_element"] = analyze_json(
                                            obj[0], depth + 1
                                        )
                                else:
                                    analysis["type"] = type(obj).__name__
                                    analysis["value"] = str(obj)
                                return analysis

                            file_info = {
                                "type": "json",
                                "structure": analyze_json(data),
                            }
                            results[f] = file_info
                        except:
                            errors.append(f"Invalid JSON in {f}")
                except:
                    errors.append(f"Error reading JSON {f}")

    # Return format is inconsistent and unclear
    if errors:
        return {"results": results, "errors": errors}
    else:
        return results


def main():
    import sys

    if len(sys.argv) < 2:
        print("Usage: python messy_original.py <directory>")
        return

    dir_path = sys.argv[1]
    result = process_files_complex(dir_path)

    if result is None:
        print("Directory not found!")
    elif isinstance(result, dict) and "errors" in result:
        print("Processing completed with errors:")
        print(f"Processed {len(result['results'])} files")
        print(f"Errors: {result['errors']}")
    else:
        print(f"Processed {len(result)} files successfully")
        for filename, info in result.items():
            print(f"  {filename}: {info['type']} file")


if __name__ == "__main__":
    main()
