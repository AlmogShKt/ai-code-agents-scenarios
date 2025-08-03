"""
REFACTORED CLEAN CODE - File Processing Function
AI-Assisted Refactoring with Comprehensive Documentation

This module demonstrates how AI tools can help refactor complex,
undocumented code into clean, maintainable, and well-documented functions.

The refactoring process involved:
1. Breaking down the monolithic function into smaller, focused functions
2. Adding comprehensive type hints and docstrings
3. Implementing proper error handling with specific exceptions
4. Optimizing algorithms for better performance
5. Creating a clear, consistent API
"""

import os
import json
import csv
from typing import Dict, List, Any, Optional, Union, Tuple
from pathlib import Path
from collections import Counter
import logging

# Configure logging for better debugging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FileProcessingError(Exception):
    """Custom exception for file processing errors."""

    pass


class FileProcessor:
    """
    A clean, well-documented file processor that analyzes different file types.

    This class replaces the original messy function with a clean, modular design
    that's easy to understand, test, and maintain.
    """

    def __init__(self, supported_types: Optional[List[str]] = None):
        """
        Initialize the FileProcessor.

        Args:
            supported_types: List of file extensions to process (default: ['txt', 'csv', 'json'])
        """
        self.supported_types = supported_types or ["txt", "csv", "json"]
        self.processed_files = 0
        self.errors = []

    def process_directory(self, directory_path: Union[str, Path]) -> Dict[str, Any]:
        """
        Process all supported files in a directory.

        Args:
            directory_path: Path to the directory containing files to process

        Returns:
            Dictionary containing processing results and metadata

        Raises:
            FileProcessingError: If directory doesn't exist or isn't accessible
        """
        dir_path = Path(directory_path)

        # Input validation with clear error messages
        if not dir_path.exists():
            raise FileProcessingError(f"Directory does not exist: {directory_path}")

        if not dir_path.is_dir():
            raise FileProcessingError(f"Path is not a directory: {directory_path}")

        results = {}
        self.processed_files = 0
        self.errors = []

        # Get all files with supported extensions
        supported_files = self._get_supported_files(dir_path)
        logger.info(f"Found {len(supported_files)} supported files in {directory_path}")

        # Process each file with appropriate handler
        for file_path in supported_files:
            try:
                file_info = self._process_single_file(file_path)
                results[file_path.name] = file_info
                self.processed_files += 1

            except Exception as e:
                error_msg = f"Error processing {file_path.name}: {str(e)}"
                self.errors.append(error_msg)
                logger.warning(error_msg)

        # Return comprehensive results
        return {
            "files": results,
            "metadata": {
                "directory": str(directory_path),
                "total_files_found": len(supported_files),
                "successfully_processed": self.processed_files,
                "errors": self.errors,
                "supported_types": self.supported_types,
            },
        }

    def _get_supported_files(self, directory: Path) -> List[Path]:
        """
        Get all files with supported extensions from the directory.

        Args:
            directory: Directory path to scan

        Returns:
            List of Path objects for supported files
        """
        supported_files = []

        try:
            for file_path in directory.iterdir():
                if file_path.is_file():
                    extension = file_path.suffix.lstrip(".").lower()
                    if extension in self.supported_types:
                        supported_files.append(file_path)

        except PermissionError:
            raise FileProcessingError(
                f"Permission denied accessing directory: {directory}"
            )

        return supported_files

    def _process_single_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Process a single file based on its extension.

        Args:
            file_path: Path to the file to process

        Returns:
            Dictionary containing file analysis results
        """
        extension = file_path.suffix.lstrip(".").lower()

        # Dispatch to appropriate processor based on file type
        processors = {
            "txt": self._process_text_file,
            "csv": self._process_csv_file,
            "json": self._process_json_file,
        }

        processor = processors.get(extension)
        if not processor:
            raise FileProcessingError(f"Unsupported file type: {extension}")

        return processor(file_path)

    def _process_text_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Process a text file and analyze its content.

        Args:
            file_path: Path to the text file

        Returns:
            Dictionary containing text file analysis
        """
        try:
            # Read file with proper encoding handling
            with open(file_path, "r", encoding="utf-8", errors="replace") as file:
                content = file.read()

            lines = content.splitlines()  # More efficient than split('\n')

            # Analyze non-empty lines
            line_analyses = []
            for line_num, line in enumerate(lines, 1):
                if line.strip():  # Only process non-empty lines
                    line_analysis = self._analyze_text_line(line, line_num)
                    line_analyses.append(line_analysis)

            return {
                "type": "text",
                "encoding": "utf-8",
                "total_lines": len(lines),
                "non_empty_lines": len(line_analyses),
                "total_characters": len(content),
                "lines": line_analyses,
            }

        except UnicodeDecodeError as e:
            raise FileProcessingError(f"Encoding error in text file: {e}")
        except IOError as e:
            raise FileProcessingError(f"IO error reading text file: {e}")

    def _analyze_text_line(self, line: str, line_number: int) -> Dict[str, Any]:
        """
        Analyze a single line of text.

        Args:
            line: The text line to analyze
            line_number: Line number in the file

        Returns:
            Dictionary containing line analysis
        """
        words = line.split()

        # Use Counter for efficient word counting (suggested by AI)
        word_counts = Counter(words)

        return {
            "line_number": line_number,
            "character_count": len(line),
            "word_count": len(words),
            "unique_words": len(word_counts),
            "word_frequencies": dict(word_counts),
        }

    def _process_csv_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Process a CSV file and analyze its structure.

        Args:
            file_path: Path to the CSV file

        Returns:
            Dictionary containing CSV file analysis
        """
        try:
            # Use Python's csv module for robust parsing
            with open(file_path, "r", encoding="utf-8", newline="") as file:
                # Detect CSV dialect automatically
                sample = file.read(1024)
                file.seek(0)

                try:
                    dialect = csv.Sniffer().sniff(sample)
                except csv.Error:
                    dialect = csv.excel  # Fallback to default

                reader = csv.DictReader(file, dialect=dialect)

                # Process all rows efficiently
                rows = list(reader)
                headers = reader.fieldnames or []

                # Analyze column types and statistics
                column_stats = self._analyze_csv_columns(rows, headers)

                return {
                    "type": "csv",
                    "headers": headers,
                    "row_count": len(rows),
                    "column_count": len(headers),
                    "column_statistics": column_stats,
                    "sample_rows": rows[:5],  # Include first 5 rows as sample
                }

        except csv.Error as e:
            raise FileProcessingError(f"CSV parsing error: {e}")
        except IOError as e:
            raise FileProcessingError(f"IO error reading CSV file: {e}")

    def _analyze_csv_columns(
        self, rows: List[Dict[str, str]], headers: List[str]
    ) -> Dict[str, Dict[str, Any]]:
        """
        Analyze CSV columns for data types and statistics.

        Args:
            rows: List of row dictionaries
            headers: List of column headers

        Returns:
            Dictionary mapping column names to their statistics
        """
        column_stats = {}

        for header in headers:
            values = [row.get(header, "") for row in rows]
            non_empty_values = [v for v in values if v.strip()]

            column_stats[header] = {
                "total_values": len(values),
                "non_empty_values": len(non_empty_values),
                "unique_values": len(set(non_empty_values)),
                "sample_values": non_empty_values[:3],  # First 3 non-empty values
            }

        return column_stats

    def _process_json_file(self, file_path: Path) -> Dict[str, Any]:
        """
        Process a JSON file and analyze its structure.

        Args:
            file_path: Path to the JSON file

        Returns:
            Dictionary containing JSON file analysis
        """
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

            # Analyze JSON structure recursively
            structure_analysis = self._analyze_json_structure(data)

            return {
                "type": "json",
                "structure": structure_analysis,
                "estimated_size": file_path.stat().st_size,
            }

        except json.JSONDecodeError as e:
            raise FileProcessingError(f"Invalid JSON format: {e}")
        except IOError as e:
            raise FileProcessingError(f"IO error reading JSON file: {e}")

    def _analyze_json_structure(
        self, obj: Any, depth: int = 0, max_depth: int = 10
    ) -> Dict[str, Any]:
        """
        Recursively analyze JSON structure with depth limiting.

        Args:
            obj: JSON object to analyze
            depth: Current recursion depth
            max_depth: Maximum recursion depth to prevent infinite loops

        Returns:
            Dictionary containing structure analysis
        """
        analysis = {"depth": depth}

        # Prevent infinite recursion
        if depth > max_depth:
            analysis["type"] = "max_depth_exceeded"
            return analysis

        if isinstance(obj, dict):
            analysis.update(
                {"type": "object", "key_count": len(obj), "keys": list(obj.keys())}
            )

            # Analyze nested structures for first few keys
            if depth < 3:  # Limit detailed analysis to prevent excessive output
                nested_analysis = {}
                for key, value in list(obj.items())[:5]:  # Analyze first 5 keys
                    nested_analysis[key] = self._analyze_json_structure(
                        value, depth + 1, max_depth
                    )
                analysis["nested_sample"] = nested_analysis

        elif isinstance(obj, list):
            analysis.update({"type": "array", "length": len(obj)})

            # Analyze first element if array is not empty
            if obj and depth < 3:
                analysis["element_sample"] = self._analyze_json_structure(
                    obj[0], depth + 1, max_depth
                )

        else:
            analysis.update(
                {
                    "type": type(obj).__name__,
                    "sample_value": str(obj)[:100],  # Limit string length
                }
            )

        return analysis


def process_files(
    directory_path: Union[str, Path], supported_types: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Convenience function to process files in a directory.

    This is the main public API that replaces the original messy function.

    Args:
        directory_path: Path to directory containing files to process
        supported_types: List of file extensions to process (optional)

    Returns:
        Dictionary containing processing results and metadata

    Example:
        >>> results = process_files('my_data_folder')
        >>> print(f"Processed {results['metadata']['successfully_processed']} files")
    """
    processor = FileProcessor(supported_types)
    return processor.process_directory(directory_path)


def main():
    """
    Command-line interface for the file processor.

    Demonstrates clean argument handling and user-friendly output.
    """
    import sys

    if len(sys.argv) < 2:
        print("File Processor - AI-Refactored Version")
        print("Usage: python refactored_clean.py <directory> [file_types...]")
        print("Example: python refactored_clean.py ./data txt csv json")
        return

    directory_path = sys.argv[1]
    supported_types = sys.argv[2:] if len(sys.argv) > 2 else None

    try:
        results = process_files(directory_path, supported_types)

        # Display results in a user-friendly format
        metadata = results["metadata"]
        print(f"\n📁 Directory: {metadata['directory']}")
        print(f"🔍 Found {metadata['total_files_found']} supported files")
        print(f"✅ Successfully processed: {metadata['successfully_processed']}")

        if metadata["errors"]:
            print(f"❌ Errors: {len(metadata['errors'])}")
            for error in metadata["errors"]:
                print(f"   • {error}")

        print(f"\n📊 File Analysis Summary:")
        for filename, info in results["files"].items():
            file_type = info["type"].upper()

            if info["type"] == "text":
                print(
                    f"   📄 {filename} ({file_type}): {info['non_empty_lines']} lines, {info['total_characters']} chars"
                )
            elif info["type"] == "csv":
                print(
                    f"   📈 {filename} ({file_type}): {info['row_count']} rows, {info['column_count']} columns"
                )
            elif info["type"] == "json":
                structure_type = info["structure"]["type"]
                print(f"   📋 {filename} ({file_type}): {structure_type} structure")

        print(f"\n🎉 Processing complete!")

    except FileProcessingError as e:
        print(f"❌ Processing Error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
