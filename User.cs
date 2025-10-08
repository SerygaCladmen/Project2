
using System;
using System.Collections.Generic;

namespace TaskManagementSystem
{
    public class User
    {
        public int Id { get; set; }
        public string Name { get; set; }
        public string Email { get; set; }
        public UserRole Role { get; set; }
        public DateTime CreatedAt { get; set; }
        public List<Task> AssignedTasks { get; set; }
        public List<Project> Projects { get; set; }

        public User()
        {
            AssignedTasks = new List<Task>();
            Projects = new List<Project>();
            CreatedAt = DateTime.Now;
        }

        public Task CreateTask(string title, string description, int projectId)
        {
            var task = new Task
            {
                Title = title,
                Description = description,
                Status = TaskStatus.New,
                CreatedAt = DateTime.Now,
                ProjectId = projectId,
                AssignedUserId = this.Id
            };
            return task;
        }

        public void AssignTask(Task task, User assignee)
        {
            task.AssignedUserId = assignee.Id;
            assignee.AssignedTasks.Add(task);
        }

        public void UpdateProfile(string name, string email)
        {
            Name = name;
            Email = email;
        }

        public bool Login(string email, string password)
        {
            // Логика аутентификации
            return true;
        }

        public void Logout()
        {
            // Логика выхода из системы
        }
    }

    public enum UserRole
    {
        Admin,
        Manager,
        Developer,
        Tester
    }
}
