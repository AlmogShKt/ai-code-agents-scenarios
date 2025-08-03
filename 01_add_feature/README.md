# Scenario 1: Add Feature - Task Manager API

## 🎯 Challenge

Add a new `POST /complete-task/:id` endpoint to an existing task manager API. The endpoint should:

- Mark a task as completed
- Update the completion timestamp
- Validate that the task exists
- Return appropriate success/error responses

## 🤖 How Copilot Helped

1. **Boilerplate Generation**: Quickly generated the Flask route structure
2. **Input Validation**: Suggested comprehensive validation patterns
3. **Error Handling**: Recommended proper HTTP status codes and error messages
4. **Test Cases**: Generated thorough test scenarios including edge cases

## 📁 Files

- `app.py` - Main Flask application with the new endpoint
- `test_app.py` - Comprehensive test suite
- `requirements.txt` - Python dependencies

## 🚀 Running the Code

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py

# Run tests
pytest test_app.py -v
```

## 🧪 Testing the Endpoint

```bash
# Create a task first
curl -X POST http://localhost:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn AI coding", "description": "Practice with Copilot"}'

# Complete the task (use the returned task ID)
curl -X POST http://localhost:5000/complete-task/1 \
  -H "Content-Type: application/json"
```

## 🎓 Key Learnings

- AI excels at generating consistent API patterns
- Prompting with specific requirements gets better results
- Always review AI-generated validation logic
- Test generation is a major time-saver with AI
