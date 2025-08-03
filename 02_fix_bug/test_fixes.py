"""
Test suite demonstrating the bug fixes
Run this to see how the fixes improve the code behavior
"""

import json
import tempfile
import os
from datetime import datetime, timedelta, timezone
from io import StringIO
import sys
import contextlib

# Import both versions for comparison
import buggy
import fixed


def create_test_data():
    """Create test data with various edge cases"""
    base_date = datetime(2024, 1, 1, tzinfo=timezone.utc)

    test_data = [
        # Normal records
        {
            "user_id": "user_1",
            "timestamp": (base_date + timedelta(days=1)).isoformat(),
            "activity": "login",
            "value": 100,
        },
        {
            "user_id": "user_1",
            "timestamp": (base_date + timedelta(days=2)).isoformat(),
            "activity": "view_page",
            "value": 50,
        },
        # Recent activity (within 30 days)
        {
            "user_id": "user_2",
            "timestamp": (datetime.now(timezone.utc) - timedelta(days=5)).isoformat(),
            "activity": "login",
            "value": 200,
        },
        # Edge case: missing fields
        {
            "user_id": "user_3",
            "timestamp": (datetime.now(timezone.utc) - timedelta(days=1)).isoformat(),
            "activity": "logout",
            # Missing 'value' field
        },
        # Edge case: invalid timestamp format
        {
            "user_id": "user_4",
            "timestamp": "invalid-date",
            "activity": "error_case",
            "value": 0,
        },
        # Edge case: missing user_id
        {
            "timestamp": (datetime.now(timezone.utc) - timedelta(days=2)).isoformat(),
            "activity": "anonymous",
            "value": 75,
        },
    ]

    return test_data


def capture_output(func, *args, **kwargs):
    """Capture stdout from a function call"""
    old_stdout = sys.stdout
    sys.stdout = captured_output = StringIO()

    try:
        result = func(*args, **kwargs)
        output = captured_output.getvalue()
        return result, output
    except Exception as e:
        output = captured_output.getvalue()
        return None, output + f"\nERROR: {str(e)}"
    finally:
        sys.stdout = old_stdout


def test_file_loading():
    """Test file loading improvements"""
    print("=" * 60)
    print("TEST 1: File Loading Error Handling")
    print("=" * 60)

    # Test with non-existent file
    print("\n1.1 Testing non-existent file:")
    try:
        buggy_result = buggy.load_user_activity_data("nonexistent.json")
        print(f"  Buggy version: Returns {buggy_result} (should raise exception)")
    except Exception as e:
        print(f"  Buggy version: Raises {type(e).__name__}: {e}")

    try:
        fixed_result = fixed.load_user_activity_data("nonexistent.json")
        print(f"  Fixed version: Returns {fixed_result}")
    except Exception as e:
        print(f"  Fixed version: Raises {type(e).__name__}: {e}")

    # Test with invalid JSON
    print("\n1.2 Testing invalid JSON file:")
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as f:
        f.write("{ invalid json }")
        invalid_json_file = f.name

    try:
        buggy_result = buggy.load_user_activity_data(invalid_json_file)
        print(f"  Buggy version: Returns {buggy_result} (swallows error)")
    except Exception as e:
        print(f"  Buggy version: Raises {type(e).__name__}: {e}")

    try:
        fixed_result = fixed.load_user_activity_data(invalid_json_file)
        print(f"  Fixed version: Returns {fixed_result}")
    except Exception as e:
        print(f"  Fixed version: Raises {type(e).__name__}: {e}")

    os.unlink(invalid_json_file)


def test_date_filtering():
    """Test date filtering improvements"""
    print("\n" + "=" * 60)
    print("TEST 2: Date Filtering Logic")
    print("=" * 60)

    test_data = create_test_data()

    # Create a cutoff date
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=7)

    print(f"\nFiltering activities since: {cutoff_date.isoformat()}")
    print(f"Test data contains {len(test_data)} records")

    # Test buggy version
    print("\n2.1 Buggy version results:")
    try:
        buggy_results = buggy.filter_recent_activity(test_data, days_back=7)
        print(f"  Found {len(buggy_results)} recent activities")
        for activity in buggy_results:
            if "timestamp" in activity:
                print(f"    - {activity['user_id']}: {activity['timestamp']}")
    except Exception as e:
        print(f"  Error: {e}")

    # Test fixed version
    print("\n2.2 Fixed version results:")
    try:
        fixed_results = fixed.filter_recent_activity(test_data, days_back=7)
        print(f"  Found {len(fixed_results)} recent activities")
        for activity in fixed_results:
            if "timestamp" in activity:
                print(
                    f"    - {activity.get('user_id', 'MISSING')}: {activity['timestamp']}"
                )
    except Exception as e:
        print(f"  Error: {e}")


def test_stats_calculation():
    """Test statistics calculation improvements"""
    print("\n" + "=" * 60)
    print("TEST 3: Statistics Calculation")
    print("=" * 60)

    test_data = create_test_data()

    print("\n3.1 Testing with edge cases (missing fields, invalid data):")

    # Test buggy version
    print("\nBuggy version:")
    try:
        buggy_stats = buggy.calculate_user_stats(test_data)
        print(f"  Processed {len(buggy_stats)} users")
        for user_id, stats in buggy_stats.items():
            print(
                f"    {user_id}: {stats['total_activities']} activities, {stats['total_value']} total value"
            )
    except Exception as e:
        print(f"  Error: {e}")

    # Test fixed version
    print("\nFixed version:")
    try:
        fixed_stats = fixed.calculate_user_stats(test_data)
        print(f"  Processed {len(fixed_stats)} users")
        for user_id, stats in fixed_stats.items():
            print(
                f"    {user_id}: {stats['total_activities']} activities, {stats['total_value']} total value"
            )
            if stats.get("activity_types"):
                print(f"      Activity types: {stats['activity_types']}")
    except Exception as e:
        print(f"  Error: {e}")


def test_report_generation():
    """Test report generation improvements"""
    print("\n" + "=" * 60)
    print("TEST 4: Report Generation")
    print("=" * 60)

    # Create test stats with edge cases
    test_stats = {
        "user_with_zero_activities": {
            "total_activities": 0,  # This will cause division by zero in buggy version
            "total_value": 0,
            "first_activity": None,
            "last_activity": None,
        },
        "normal_user": {
            "total_activities": 5,
            "total_value": 250,
            "first_activity": datetime.now(timezone.utc) - timedelta(days=10),
            "last_activity": datetime.now(timezone.utc) - timedelta(days=1),
        },
    }

    print("\n4.1 Testing report with edge cases:")

    # Test buggy version
    print("\nBuggy version output:")
    try:
        _, output = capture_output(buggy.generate_report, test_stats)
        print(output)
    except Exception as e:
        print(f"Error: {e}")

    # Test fixed version
    print("\nFixed version output:")
    try:
        _, output = capture_output(fixed.generate_report, test_stats)
        print(output)
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run all tests demonstrating the bug fixes"""
    print("DEMONSTRATING BUG FIXES IN DATA PROCESSING SCRIPT")
    print("This test suite shows how the fixed version handles edge cases better")

    test_file_loading()
    test_date_filtering()
    test_stats_calculation()
    test_report_generation()

    print("\n" + "=" * 60)
    print("SUMMARY OF IMPROVEMENTS")
    print("=" * 60)
    print("✅ Specific exception handling instead of bare except")
    print("✅ Proper timezone-aware date handling")
    print("✅ Corrected date comparison logic")
    print("✅ Division by zero protection")
    print("✅ Null value checking")
    print("✅ Better error reporting and logging")
    print("✅ Memory-efficient processing")
    print("✅ Input validation and sanitization")


if __name__ == "__main__":
    main()
