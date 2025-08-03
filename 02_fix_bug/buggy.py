"""
BUGGY VERSION - Data Processing Script
DO NOT USE IN PRODUCTION

This script contains several intentional bugs to demonstrate common issues
that AI tools can help identify and fix.
"""

import json
import sys
from datetime import datetime, timedelta


def load_user_activity_data(filename):
    """Load user activity data from JSON file"""
    try:
        with open(filename, "r") as f:
            data = json.load(f)
        return data
    except:  # BUG: Too broad exception handling
        print("Error loading file")
        return []


def filter_recent_activity(data, days_back=7):
    """Filter activities from the last N days"""
    # BUG: Incorrect timezone handling
    cutoff_date = datetime.now() - timedelta(days=days_back)

    recent_activities = []
    for activity in data:
        try:
            # BUG: Not handling timezone properly
            activity_date = datetime.fromisoformat(activity["timestamp"])

            # BUG: Wrong comparison logic - should be >= not >
            if activity_date > cutoff_date:
                recent_activities.append(activity)
        except:  # BUG: Too broad exception handling
            continue  # BUG: Silently ignoring errors

    return recent_activities


def calculate_user_stats(activities):
    """Calculate statistics for each user"""
    user_stats = {}

    # BUG: Loading all data into memory inefficiently
    for activity in activities:
        user_id = activity["user_id"]

        if user_id not in user_stats:
            user_stats[user_id] = {
                "total_activities": 0,
                "total_value": 0,
                "first_activity": None,
                "last_activity": None,
            }

        user_stats[user_id]["total_activities"] += 1
        user_stats[user_id]["total_value"] += activity.get("value", 0)

        # BUG: Incorrect date comparison logic
        activity_date = datetime.fromisoformat(activity["timestamp"])

        if user_stats[user_id]["first_activity"] is None:
            user_stats[user_id]["first_activity"] = activity_date
        elif activity_date < user_stats[user_id]["first_activity"]:
            user_stats[user_id]["first_activity"] = activity_date

        if user_stats[user_id]["last_activity"] is None:
            user_stats[user_id]["last_activity"] = activity_date
        elif activity_date > user_stats[user_id]["last_activity"]:
            user_stats[user_id]["last_activity"] = activity_date

    return user_stats


def format_date_range(start_date, end_date):
    """Format date range for display"""
    # BUG: Not handling None values properly
    start_str = start_date.strftime("%Y-%m-%d")
    end_str = end_date.strftime("%Y-%m-%d")
    return f"{start_str} to {end_str}"


def generate_report(user_stats):
    """Generate a summary report"""
    print("\n=== User Activity Report ===")

    for user_id, stats in user_stats.items():
        print(f"\nUser: {user_id}")
        print(f"  Total Activities: {stats['total_activities']}")
        print(f"  Total Value: {stats['total_value']}")

        # BUG: Not checking for None values before formatting
        date_range = format_date_range(stats["first_activity"], stats["last_activity"])
        print(f"  Activity Period: {date_range}")

        # BUG: Division by zero not handled
        avg_value = stats["total_value"] / stats["total_activities"]
        print(f"  Average Value: {avg_value:.2f}")


def main():
    if len(sys.argv) != 2:
        print("Usage: python buggy.py <data_file.json>")
        sys.exit(1)

    filename = sys.argv[1]

    # Load data
    print(f"Loading data from {filename}...")
    data = load_user_activity_data(filename)

    if not data:
        print("No data loaded!")
        return

    print(f"Loaded {len(data)} activities")

    # Filter recent activities
    print("Filtering recent activities...")
    recent_data = filter_recent_activity(data, days_back=30)
    print(f"Found {len(recent_data)} recent activities")

    # Calculate stats
    print("Calculating user statistics...")
    stats = calculate_user_stats(recent_data)

    # Generate report
    generate_report(stats)


if __name__ == "__main__":
    main()
