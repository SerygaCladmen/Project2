
using System;
using System.Collections.Generic;

namespace TaskManagementSystem
{
    public class Task
    {
        public int Id { get; set; }
        public string Title { get; set; }
        public string Description { get; set; }
        public TaskStatus Status { get; set; }
        public TaskPriority Priority { get; set; }
        public DateTime? DueDate { get; set; }
        public DateTime CreatedAt { get; set; }
        public DateTime UpdatedAt { get; set; }
        public int ProjectId { get; set; }
        public int AssignedUserId { get; set; }
        public List<Comment> Comments { get; set; }

        public Task()
        {
            Comments = new List<Comment>();
            Status = TaskStatus.New;
            Priority = TaskPriority.Medium;
            CreatedAt = DateTime.Now;
            UpdatedAt = DateTime.Now;
        }

        public void UpdateStatus(TaskStatus newStatus)
        {
            Status = newStatus;
            UpdatedAt = DateTime.Now;
        }

        public void SetDueDate(DateTime dueDate)
        {
            DueDate = dueDate;
            UpdatedAt = DateTime.Now;
        }

        public void AddComment(string text, int authorId)
        {
            var comment = new Comment
            {
                Text = text,
                CreatedAt = DateTime.Now,
                AuthorId = authorId,
                TaskId = this.Id
            };
            Comments.Add(comment);
        }

        public void AssignUser(int userId)
        {
            AssignedUserId = userId;
            UpdatedAt = DateTime.Now;
        }

        public void UpdatePriority(TaskPriority priority)
        {
            Priority = priority;
            UpdatedAt = DateTime.Now;
        }
    }

    public enum TaskStatus
    {
        New,
        InProgress,
        OnHold,
        Completed,
        Cancelled
    }

    public enum TaskPriority
    {
        Low,
        Medium,
        High,
        Critical
    }
}
