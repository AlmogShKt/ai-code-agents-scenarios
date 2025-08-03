# Scenario 2: Fix Bug - Data Processing Script

## 🎯 Challenge

Debug a Python script that processes user activity data. The script has several subtle bugs:

- Incorrect date calculations
- Poor error handling
- Logic errors in data filtering
- Memory inefficiency

## 🐛 Bugs Found

1. **Date Logic Error**: Using wrong timezone conversions
2. **Exception Handling**: Catching too broad exceptions
3. **Data Filtering**: Off-by-one errors in date ranges
4. **Memory Issues**: Loading entire dataset into memory unnecessarily

## 🤖 How Copilot Helped

1. **Bug Identification**: Highlighted common datetime pitfalls
2. **Exception Patterns**: Suggested specific exception types to catch
3. **Code Review**: Pointed out potential logic errors
4. **Performance**: Recommended generator patterns for large datasets

## 📁 Files

- `buggy.py` - Original script with bugs (don't run this on important data!)
- `fixed.py` - Corrected version with detailed comments
- `sample_data.json` - Test data to verify the fixes
- `test_fixes.py` - Tests that demonstrate the bug fixes

## 🚀 Running the Code

```bash
# Generate sample data
python -c "
import json
from datetime import datetime, timedelta
data = []
base_date = datetime(2024, 1, 1)
for i in range(100):
    data.append({
        'user_id': f'user_{i % 10}',
        'timestamp': (base_date + timedelta(days=i, hours=i % 24)).isoformat(),
        'activity': ['login', 'view_page', 'logout'][i % 3],
        'value': i * 10
    })
with open('sample_data.json', 'w') as f:
    json.dump(data, f, indent=2)
"

# Run the fixed version
python fixed.py sample_data.json

# Run tests to see the differences
python test_fixes.py
```

## 🔍 Key Bug Fixes

- Fixed timezone handling with proper UTC conversion
- Replaced bare `except:` with specific exception types
- Corrected date range logic (inclusive vs exclusive bounds)
- Implemented streaming data processing for memory efficiency

## 🎓 Key Learnings

- AI is excellent at spotting common bug patterns
- Always be specific about datetime requirements when prompting
- AI can suggest more robust error handling patterns
- Code review with AI helps catch edge cases
