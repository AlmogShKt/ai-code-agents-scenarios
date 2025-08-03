// BEFORE: Original TaskCard component with accessibility and design issues
// This represents typical component code that could benefit from AI-assisted improvements

import React, { useState } from "react";
import "./TaskCard.css";

const TaskCard = ({ task, onComplete, onEdit }) => {
  const [loading, setLoading] = useState(false);

  const handleComplete = async () => {
    setLoading(true);
    try {
      await onComplete(task.id);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="task-card">
      <div className="task-header">
        <h3>{task.title}</h3>
        <span className={`priority ${task.priority}`}>{task.priority}</span>
      </div>

      <p>{task.description}</p>

      <div className="task-meta">
        <span>Due: {task.dueDate}</span>
        <span>Status: {task.completed ? "Done" : "Pending"}</span>
      </div>

      <div className="task-actions">
        <button onClick={handleComplete} disabled={loading || task.completed}>
          {loading
            ? "Loading..."
            : task.completed
            ? "Completed"
            : "Mark Complete"}
        </button>
        <button onClick={() => onEdit(task.id)}>Edit</button>
      </div>
    </div>
  );
};

export default TaskCard;
