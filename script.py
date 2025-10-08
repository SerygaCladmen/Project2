# Создаю структуру данных для системы управления задачами
import csv
import json
from datetime import datetime

# Определение основных сущностей системы управления задачами
system_entities = {
    "User": {
        "attributes": ["id", "name", "email", "role", "created_at"],
        "methods": ["createTask()", "assignTask()", "updateProfile()", "login()", "logout()"],
        "relationships": ["creates Tasks", "assigned to Tasks", "belongs to Projects"]
    },
    "Task": {
        "attributes": ["id", "title", "description", "status", "priority", "due_date", "created_at", "updated_at"],
        "methods": ["updateStatus()", "setDueDate()", "addComment()", "assignUser()", "updatePriority()"],
        "relationships": ["belongs to Project", "assigned to User", "has Comments", "has Status"]
    },
    "Project": {
        "attributes": ["id", "name", "description", "start_date", "end_date", "status", "created_at"],
        "methods": ["createTask()", "addMember()", "updateStatus()", "generateReport()", "setDeadline()"],
        "relationships": ["contains Tasks", "has Users", "managed by User"]
    },
    "Status": {
        "attributes": ["id", "name", "description", "color", "order"],
        "methods": ["updateName()", "setColor()", "changeOrder()"],
        "relationships": ["used by Tasks"]
    },
    "Comment": {
        "attributes": ["id", "text", "created_at", "author_id", "task_id"],
        "methods": ["editText()", "delete()", "getAuthor()"],
        "relationships": ["belongs to Task", "created by User"]
    }
}

# Сохраняю данные о сущностях в CSV
entities_data = []
for entity, details in system_entities.items():
    for attr in details["attributes"]:
        entities_data.append([entity, "attribute", attr])
    for method in details["methods"]:
        entities_data.append([entity, "method", method])
    for rel in details["relationships"]:
        entities_data.append([entity, "relationship", rel])

# Создаю CSV файл с данными о сущностях
with open('task_management_entities.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Entity', 'Type', 'Details'])
    writer.writerows(entities_data)

print("Создана структура сущностей системы управления задачами")
print(f"Количество сущностей: {len(system_entities)}")

# Создаю данные для диаграммы последовательности "Пользователь создает задачу"
sequence_steps = [
    {"step": 1, "from": "User", "to": "UI", "action": "clickCreateTask()", "description": "Пользователь нажимает кнопку создания задачи"},
    {"step": 2, "from": "UI", "to": "TaskController", "action": "createTaskRequest()", "description": "UI отправляет запрос на создание задачи"},
    {"step": 3, "from": "TaskController", "to": "TaskService", "action": "validateTaskData()", "description": "Контроллер проверяет данные задачи"},
    {"step": 4, "from": "TaskService", "to": "Database", "action": "insertTask()", "description": "Сервис сохраняет задачу в базу данных"},
    {"step": 5, "from": "Database", "to": "TaskService", "action": "taskCreated", "description": "База данных подтверждает создание"},
    {"step": 6, "from": "TaskService", "to": "TaskController", "action": "taskObject", "description": "Сервис возвращает объект задачи"},
    {"step": 7, "from": "TaskController", "to": "UI", "action": "successResponse", "description": "Контроллер отправляет успешный ответ"},
    {"step": 8, "from": "UI", "to": "User", "action": "showConfirmation", "description": "UI показывает подтверждение создания"}
]

# Создаю данные для диаграммы состояний задачи
task_states = [
    {"from_state": "None", "to_state": "New", "event": "createTask", "description": "Задача создана"},
    {"from_state": "New", "to_state": "In Progress", "event": "startWork", "description": "Начало работы над задачей"},
    {"from_state": "In Progress", "to_state": "Completed", "event": "completeTask", "description": "Задача выполнена"},
    {"from_state": "In Progress", "to_state": "On Hold", "event": "pauseWork", "description": "Работа приостановлена"},
    {"from_state": "On Hold", "to_state": "In Progress", "event": "resumeWork", "description": "Работа возобновлена"},
    {"from_state": "New", "to_state": "Cancelled", "event": "cancelTask", "description": "Задача отменена"},
    {"from_state": "In Progress", "to_state": "Cancelled", "event": "cancelTask", "description": "Задача отменена во время работы"},
    {"from_state": "Completed", "to_state": "In Progress", "event": "reopenTask", "description": "Задача переоткрыта"}
]

# Сохраняю данные диаграммы последовательности
with open('sequence_diagram_data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Step', 'From', 'To', 'Action', 'Description'])
    for step in sequence_steps:
        writer.writerow([step['step'], step['from'], step['to'], step['action'], step['description']])

# Сохраняю данные диаграммы состояний
with open('state_diagram_data.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['From_State', 'To_State', 'Event', 'Description'])
    for state in task_states:
        writer.writerow([state['from_state'], state['to_state'], state['event'], state['description']])

print("\nСозданы данные для диаграмм:")
print(f"- Шаги диаграммы последовательности: {len(sequence_steps)}")
print(f"- Переходы состояний: {len(task_states)}")

# Создаю базовый код C# для классов системы
csharp_code_user = """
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
"""

csharp_code_task = """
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
"""

# Сохраняю код C# в файлы
with open('User.cs', 'w', encoding='utf-8') as file:
    file.write(csharp_code_user)

with open('Task.cs', 'w', encoding='utf-8') as file:
    file.write(csharp_code_task)

print("\nСозданы файлы с базовым кодом C#:")
print("- User.cs")
print("- Task.cs")

# Создаю план unit тестов
unit_tests_plan = [
    {
        "class": "User",
        "test_method": "CreateTask_ValidData_ReturnsTask",
        "description": "Тестирует создание задачи с валидными данными"
    },
    {
        "class": "User", 
        "test_method": "AssignTask_ValidTask_TaskAssigned",
        "description": "Тестирует назначение задачи пользователю"
    },
    {
        "class": "Task",
        "test_method": "UpdateStatus_ValidStatus_StatusUpdated", 
        "description": "Тестирует изменение статуса задачи"
    },
    {
        "class": "Task",
        "test_method": "AddComment_ValidComment_CommentAdded",
        "description": "Тестирует добавление комментария к задаче"
    },
    {
        "class": "Task",
        "test_method": "SetDueDate_ValidDate_DueDateSet",
        "description": "Тестирует установку срока выполнения задачи"
    }
]

# Сохраняю план тестов
with open('unit_tests_plan.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Class', 'Test_Method', 'Description'])
    for test in unit_tests_plan:
        writer.writerow([test['class'], test['test_method'], test['description']])

print(f"\nСоздан план unit тестов: {len(unit_tests_plan)} тестов")
