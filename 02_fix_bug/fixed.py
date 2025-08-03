"""
FIXED VERSION - Data Processing Script
AI-Assisted Bug Fixes Applied

This script demonstrates how AI tools helped identify and fix common bugs
in data processing code. Each fix is documented with comments explaining
the issue and solution.
"""

import json
import sys
from datetime import datetime, timedelta, timezone
import logging

# Set up proper logging instead of print statements
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


def load_user_activity_data(filename):
    """
    Load user activity data from JSON file with proper error handling

    FIXES APPLIED:
    - Specific exception handling instead of bare except
    - Proper error logging with context
    - More descriptive error messages
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Validate data structure
        if not isinstance(data, list):
            raise ValueError("Data file must contain a JSON array")

        logger.info(f"Successfully loaded {len(data)} records from {filename}")
        return data

    except FileNotFoundError:
        logger.error(f"File not found: {filename}")
        raise
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON in file {filename}: {e}")
        raise
    except ValueError as e:
        logger.error(f"Data validation error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error loading {filename}: {e}")
        raise


def filter_recent_activity(data, days_back=7):
    """
    Filter activities from the last N days with proper timezone handling

    FIXES APPLIED:
    - Proper UTC timezone handling
    - Corrected comparison logic (>= instead of >)
    - Specific exception handling for date parsing
    - Error reporting instead of silent failures
    """
    # FIX: Use UTC timezone for consistent date comparisons
    cutoff_date = datetime.now(timezone.utc) - timedelta(days=days_back)
    logger.info(f"Filtering activities since {cutoff_date.isoformat()}")

    recent_activities = []
    skipped_count = 0

    for i, activity in enumerate(data):
        try:
            # Validate required fields
            if "timestamp" not in activity:
                logger.warning(f"Record {i} missing timestamp field")
                skipped_count += 1
                continue

            # FIX: Parse timestamp with timezone awareness
            timestamp_str = activity["timestamp"]
            if timestamp_str.endswith("Z"):
                # Handle Zulu time format
                activity_date = datetime.fromisoformat(
                    timestamp_str.replace("Z", "+00:00")
                )
            elif "+" in timestamp_str or timestamp_str.endswith(("UTC", "GMT")):
                # Handle timezone-aware timestamps
                activity_date = datetime.fromisoformat(timestamp_str)
            else:
                # Assume UTC for naive timestamps
                activity_date = datetime.fromisoformat(timestamp_str).replace(
                    tzinfo=timezone.utc
                )

            # FIX: Correct comparison logic - include activities ON the cutoff date
            if activity_date >= cutoff_date:
                recent_activities.append(activity)

        except ValueError as e:
            logger.warning(
                f"Invalid timestamp in record {i}: {activity.get('timestamp', 'missing')} - {e}"
            )
            skipped_count += 1
            continue
        except Exception as e:
            logger.error(f"Unexpected error processing record {i}: {e}")
            skipped_count += 1
            continue

    if skipped_count > 0:
        logger.warning(f"Skipped {skipped_count} records due to errors")

    logger.info(
        f"Found {len(recent_activities)} activities in the last {days_back} days"
    )
    return recent_activities


def calculate_user_stats(activities):
    """
    Calculate statistics for each user with memory-efficient processing

    FIXES APPLIED:
    - Better error handling for missing fields
    - Proper timezone-aware date comparisons
    - Memory-efficient processing for large datasets
    - Input validation
    """
    if not activities:
        logger.warning("No activities to process")
        return {}

    user_stats = {}
    processed_count = 0

    # FIX: Process data more efficiently for large datasets
    for activity in activities:
        try:
            # Validate required fields
            if "user_id" not in activity:
                logger.warning("Activity missing user_id field")
                continue

            user_id = activity["user_id"]

            # Initialize user stats if not exists
            if user_id not in user_stats:
                user_stats[user_id] = {
                    "total_activities": 0,
                    "total_value": 0,
                    "first_activity": None,
                    "last_activity": None,
                    "activity_types": set(),
                }

            # Update basic stats
            user_stats[user_id]["total_activities"] += 1
            user_stats[user_id]["total_value"] += activity.get("value", 0)

            # Track activity types for better insights
            if "activity" in activity:
                user_stats[user_id]["activity_types"].add(activity["activity"])

            # FIX: Proper timezone-aware date parsing and comparison
            if "timestamp" in activity:
                timestamp_str = activity["timestamp"]
                try:
                    if timestamp_str.endswith("Z"):
                        activity_date = datetime.fromisoformat(
                            timestamp_str.replace("Z", "+00:00")
                        )
                    else:
                        activity_date = datetime.fromisoformat(timestamp_str)
                        if activity_date.tzinfo is None:
                            activity_date = activity_date.replace(tzinfo=timezone.utc)

                    # Update date ranges
                    if (
                        user_stats[user_id]["first_activity"] is None
                        or activity_date < user_stats[user_id]["first_activity"]
                    ):
                        user_stats[user_id]["first_activity"] = activity_date

                    if (
                        user_stats[user_id]["last_activity"] is None
                        or activity_date > user_stats[user_id]["last_activity"]
                    ):
                        user_stats[user_id]["last_activity"] = activity_date

                except ValueError as e:
                    logger.warning(
                        f"Invalid timestamp for user {user_id}: {timestamp_str} - {e}"
                    )

            processed_count += 1

        except Exception as e:
            logger.error(f"Error processing activity for user stats: {e}")
            continue

    # Convert activity_types sets to lists for JSON serialization
    for user_id in user_stats:
        user_stats[user_id]["activity_types"] = list(
            user_stats[user_id]["activity_types"]
        )

    logger.info(f"Processed {processed_count} activities for {len(user_stats)} users")
    return user_stats


def format_date_range(start_date, end_date):
    """
    Format date range for display with proper null handling

    FIXES APPLIED:
    - Proper None value checking
    - Consistent date formatting
    - Better error handling
    """
    try:
        # FIX: Handle None values properly
        if start_date is None and end_date is None:
            return "No activity dates available"
        elif start_date is None:
            return f"Until {end_date.strftime('%Y-%m-%d %H:%M UTC')}"
        elif end_date is None:
            return f"From {start_date.strftime('%Y-%m-%d %H:%M UTC')}"
        elif start_date == end_date:
            return f"Single activity on {start_date.strftime('%Y-%m-%d %H:%M UTC')}"
        else:
            return f"{start_date.strftime('%Y-%m-%d %H:%M UTC')} to {end_date.strftime('%Y-%m-%d %H:%M UTC')}"

    except AttributeError as e:
        logger.error(f"Invalid date object in format_date_range: {e}")
        return "Invalid date range"


def generate_report(user_stats):
    """
    Generate a summary report with proper error handling

    FIXES APPLIED:
    - Division by zero handling
    - Better formatting and error handling
    - More comprehensive statistics
    """
    if not user_stats:
        print("\n=== No User Activity Data Available ===")
        return

    print("\n" + "=" * 50)
    print("         USER ACTIVITY REPORT")
    print("=" * 50)

    # Summary statistics
    total_users = len(user_stats)
    total_activities = sum(stats["total_activities"] for stats in user_stats.values())
    total_value = sum(stats["total_value"] for stats in user_stats.values())

    print(f"\nSUMMARY:")
    print(f"  Total Users: {total_users}")
    print(f"  Total Activities: {total_activities}")
    print(f"  Total Value: {total_value}")
    if total_activities > 0:
        print(f"  Average Activities per User: {total_activities / total_users:.1f}")
        print(f"  Average Value per Activity: {total_value / total_activities:.2f}")

    print(f"\nDETAILED USER STATISTICS:")
    print("-" * 50)

    # Sort users by total activities for better presentation
    sorted_users = sorted(
        user_stats.items(), key=lambda x: x[1]["total_activities"], reverse=True
    )

    for user_id, stats in sorted_users:
        print(f"\nUser: {user_id}")
        print(f"  Total Activities: {stats['total_activities']}")
        print(f"  Total Value: {stats['total_value']}")

        # FIX: Handle division by zero
        if stats["total_activities"] > 0:
            avg_value = stats["total_value"] / stats["total_activities"]
            print(f"  Average Value per Activity: {avg_value:.2f}")
        else:
            print(f"  Average Value per Activity: N/A")

        # Display activity period with proper null handling
        date_range = format_date_range(stats["first_activity"], stats["last_activity"])
        print(f"  Activity Period: {date_range}")

        # Show activity types if available
        if stats.get("activity_types"):
            print(f"  Activity Types: {', '.join(stats['activity_types'])}")


def main():
    """
    Main function with improved argument handling and error recovery
    """
    if len(sys.argv) != 2:
        print("Usage: python fixed.py <data_file.json>")
        print("Example: python fixed.py sample_data.json")
        sys.exit(1)

    filename = sys.argv[1]

    try:
        # Load data with proper error handling
        logger.info(f"Starting data processing for {filename}")
        data = load_user_activity_data(filename)

        if not data:
            logger.warning("No data loaded, exiting")
            return

        # Filter recent activities
        logger.info("Filtering recent activities...")
        recent_data = filter_recent_activity(data, days_back=30)

        if not recent_data:
            logger.warning("No recent activities found")
            print("\nNo activities found in the last 30 days.")
            return

        # Calculate stats
        logger.info("Calculating user statistics...")
        stats = calculate_user_stats(recent_data)

        # Generate report
        generate_report(stats)

        logger.info("Data processing completed successfully")

    except KeyboardInterrupt:
        logger.info("Processing interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Fatal error during processing: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
