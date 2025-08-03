// AFTER: Improved TaskCard component with AI-assisted enhancements
// This version demonstrates modern React patterns, accessibility, and responsive design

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

  const handleKeyPress = (event, action) => {
    if (event.key === "Enter" || event.key === " ") {
      event.preventDefault();
      action();
    }
  };

  const formatDueDate = (dateString) => {
    const date = new Date(dateString);
    const today = new Date();
    const diffTime = date - today;
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

    if (diffDays < 0) return "Overdue";
    if (diffDays === 0) return "Due today";
    if (diffDays === 1) return "Due tomorrow";
    return `Due in ${diffDays} days`;
  };

  const getPriorityColor = (priority) => {
    const colors = {
      high: "#ef4444",
      medium: "#f59e0b",
      low: "#10b981",
    };
    return colors[priority] || "#6b7280";
  };

  return (
    <article
      className={`task-card ${task.completed ? "task-card--completed" : ""}`}
      role="article"
      aria-labelledby={`task-title-${task.id}`}
      aria-describedby={`task-description-${task.id}`}
    >
      {/* Enhanced header with better visual hierarchy */}
      <header className="task-card__header">
        <h3 id={`task-title-${task.id}`} className="task-card__title">
          {task.title}
        </h3>
        <span
          className={`task-card__priority task-card__priority--${task.priority}`}
          style={{ "--priority-color": getPriorityColor(task.priority) }}
          aria-label={`Priority: ${task.priority}`}
        >
          {task.priority}
        </span>
      </header>

      {/* Improved description with better typography */}
      <p id={`task-description-${task.id}`} className="task-card__description">
        {task.description}
      </p>

      {/* Enhanced meta information with better formatting */}
      <div className="task-card__meta" role="group" aria-label="Task metadata">
        <div className="task-card__due-date">
          <span className="task-card__label">Due:</span>
          <time
            dateTime={task.dueDate}
            className={`task-card__date ${
              formatDueDate(task.dueDate).includes("Overdue")
                ? "task-card__date--overdue"
                : ""
            }`}
          >
            {formatDueDate(task.dueDate)}
          </time>
        </div>

        <div className="task-card__status">
          <span className="task-card__label">Status:</span>
          <span
            className={`task-card__status-badge ${
              task.completed
                ? "task-card__status-badge--completed"
                : "task-card__status-badge--pending"
            }`}
            aria-label={`Task status: ${
              task.completed ? "completed" : "pending"
            }`}
          >
            {task.completed ? "✓ Completed" : "○ Pending"}
          </span>
        </div>
      </div>

      {/* Improved action buttons with better accessibility */}
      <footer
        className="task-card__actions"
        role="group"
        aria-label="Task actions"
      >
        <button
          className={`task-card__button task-card__button--primary ${
            task.completed ? "task-card__button--completed" : ""
          }`}
          onClick={handleComplete}
          onKeyDown={(e) => handleKeyPress(e, handleComplete)}
          disabled={loading || task.completed}
          aria-describedby={`task-title-${task.id}`}
          aria-label={
            loading
              ? "Marking task as complete..."
              : task.completed
              ? "Task already completed"
              : `Mark "${task.title}" as complete`
          }
        >
          {loading && (
            <span
              className="task-card__spinner"
              aria-hidden="true"
              role="img"
              aria-label="Loading"
            />
          )}
          <span className="task-card__button-text">
            {loading
              ? "Completing..."
              : task.completed
              ? "✓ Completed"
              : "Mark Complete"}
          </span>
        </button>

        <button
          className="task-card__button task-card__button--secondary"
          onClick={() => onEdit(task.id)}
          onKeyDown={(e) => handleKeyPress(e, () => onEdit(task.id))}
          aria-describedby={`task-title-${task.id}`}
          aria-label={`Edit "${task.title}"`}
        >
          <span aria-hidden="true">✏️</span>
          <span className="task-card__button-text">Edit</span>
        </button>
      </footer>
    </article>
  );
};

export default TaskCard;
