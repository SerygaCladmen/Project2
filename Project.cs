
using System;
using System.Collections.Generic;

namespace TaskManagementSystem
{
    public class Project
    {
        public int Id { get; set; }
        public string Name { get; set; }
        public string Description { get; set; }
        public DateTime StartDate { get; set; }
        public DateTime? EndDate { get; set; }
        public ProjectStatus Status { get; set; }
        public DateTime CreatedAt { get; set; }
        public List<Task> Tasks { get; set; }
        public List<User> Members { get; set; }

        public Project()
        {
            Tasks = new List<Task>();
            Members = new List<User>();
            Status = ProjectStatus.Planning;
            CreatedAt = DateTime.Now;
        }

        public Task CreateTask(string title, string description, int assignedUserId)
        {
            var task = new Task
            {
                Title = title,
                Description = description,
                ProjectId = this.Id,
                AssignedUserId = assignedUserId,
                Status = TaskStatus.New
            };
            Tasks.Add(task);
            return task;
        }

        public void AddMember(User user)
        {
            if (!Members.Contains(user))
            {
                Members.Add(user);
                user.Projects.Add(this);
            }
        }

        public void UpdateStatus(ProjectStatus newStatus)
        {
            Status = newStatus;
        }

        public ProjectReport GenerateReport()
        {
            var completedTasks = Tasks.Count(t => t.Status == TaskStatus.Completed);
            var totalTasks = Tasks.Count;

            return new ProjectReport
            {
                ProjectId = Id,
                ProjectName = Name,
                TotalTasks = totalTasks,
                CompletedTasks = completedTasks,
                Progress = totalTasks > 0 ? (completedTasks * 100) / totalTasks : 0
            };
        }

        public void SetDeadline(DateTime deadline)
        {
            EndDate = deadline;
        }
    }

    public enum ProjectStatus
    {
        Planning,
        InProgress,
        OnHold,
        Completed,
        Cancelled
    }

    public class ProjectReport
    {
        public int ProjectId { get; set; }
        public string ProjectName { get; set; }
        public int TotalTasks { get; set; }
        public int CompletedTasks { get; set; }
        public int Progress { get; set; }
        public DateTime GeneratedAt { get; set; }

        public ProjectReport()
        {
            GeneratedAt = DateTime.Now;
        }
    }
}
