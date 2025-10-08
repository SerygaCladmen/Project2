# Создаю расширенную систему классов с дополнительными классами
extended_class_structure = """
User:
- Attributes: id: int, name: string, email: string, role: UserRole, createdAt: DateTime
- Methods: +createTask(), +assignTask(), +updateProfile(), +login(), +logout()

Task:
- Attributes: id: int, title: string, description: string, status: TaskStatus, priority: TaskPriority, dueDate: DateTime, createdAt: DateTime, updatedAt: DateTime
- Methods: +updateStatus(), +setDueDate(), +addComment(), +assignUser(), +updatePriority()

Project:
- Attributes: id: int, name: string, description: string, startDate: DateTime, endDate: DateTime, status: ProjectStatus, createdAt: DateTime
- Methods: +createTask(), +addMember(), +updateStatus(), +generateReport(), +setDeadline()

Status:
- Attributes: id: int, name: string, description: string, color: string, order: int
- Methods: +updateName(), +setColor(), +changeOrder()

Comment:
- Attributes: id: int, text: string, createdAt: DateTime, authorId: int, taskId: int
- Methods: +editText(), +delete(), +getAuthor()

TaskService:
- Methods: +validateTaskData(), +createTask(), +updateTask(), +deleteTask(), +assignTask()

ProjectManager:
- Methods: +createProject(), +assignMembers(), +generateReports(), +trackProgress()

NotificationService:
- Methods: +sendNotification(), +notifyDeadline(), +notifyStatusChange()
"""

print("Создана расширенная структура классов системы управления задачами")
print(extended_class_structure)

# Создаю данные для функциональной схемы системы
functional_components = [
    {"component": "User Interface", "type": "Input/Output", "description": "Пользовательский интерфейс для взаимодействия"},
    {"component": "Authentication Service", "type": "Process", "description": "Аутентификация и авторизация пользователей"},
    {"component": "Task Controller", "type": "Process", "description": "Контроллер для управления задачами"},
    {"component": "Project Controller", "type": "Process", "description": "Контроллер для управления проектами"},
    {"component": "Business Logic Layer", "type": "Process", "description": "Слой бизнес-логики приложения"},
    {"component": "Data Access Layer", "type": "Process", "description": "Слой доступа к данным"},
    {"component": "Database", "type": "Storage", "description": "База данных для хранения информации"},
    {"component": "Notification System", "type": "Output", "description": "Система уведомлений"},
    {"component": "Reporting Engine", "type": "Process", "description": "Генерация отчетов"}
]

# Сохраняю компоненты функциональной схемы
with open('functional_components.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Component', 'Type', 'Description'])
    for comp in functional_components:
        writer.writerow([comp['component'], comp['type'], comp['description']])

print(f"\nСоздана функциональная схема с {len(functional_components)} компонентами")

# Создаю код для дополнительных классов
project_class_code = """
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
"""

comment_class_code = """
using System;

namespace TaskManagementSystem
{
    public class Comment
    {
        public int Id { get; set; }
        public string Text { get; set; }
        public DateTime CreatedAt { get; set; }
        public DateTime? EditedAt { get; set; }
        public int AuthorId { get; set; }
        public int TaskId { get; set; }
        
        // Navigation properties
        public User Author { get; set; }
        public Task Task { get; set; }

        public Comment()
        {
            CreatedAt = DateTime.Now;
        }

        public void EditText(string newText)
        {
            Text = newText;
            EditedAt = DateTime.Now;
        }

        public void Delete()
        {
            // Логика удаления комментария
            // В реальной системе это может быть мягкое удаление
        }

        public User GetAuthor()
        {
            return Author;
        }
    }
}
"""

# Сохраняю дополнительные классы
with open('Project.cs', 'w', encoding='utf-8') as file:
    file.write(project_class_code)

with open('Comment.cs', 'w', encoding='utf-8') as file:
    file.write(comment_class_code)

print("\nСозданы дополнительные классы:")
print("- Project.cs")
print("- Comment.cs")