
using Microsoft.VisualStudio.TestTools.UnitTesting;
using System;
using System.Linq;
using TaskManagementSystem;

namespace TaskManagementSystem.Tests
{
    [TestClass]
    public class UserTests
    {
        private User testUser;

        [TestInitialize]
        public void Setup()
        {
            testUser = new User
            {
                Id = 1,
                Name = "Test User",
                Email = "test@example.com",
                Role = UserRole.Developer
            };
        }

        [TestMethod]
        public void CreateTask_ValidData_ReturnsTask()
        {
            // Arrange
            string title = "Test Task";
            string description = "Test Description";
            int projectId = 1;

            // Act
            var task = testUser.CreateTask(title, description, projectId);

            // Assert
            Assert.IsNotNull(task);
            Assert.AreEqual(title, task.Title);
            Assert.AreEqual(description, task.Description);
            Assert.AreEqual(projectId, task.ProjectId);
            Assert.AreEqual(TaskStatus.New, task.Status);
            Assert.AreEqual(testUser.Id, task.AssignedUserId);
        }

        [TestMethod]
        public void AssignTask_ValidTask_TaskAssigned()
        {
            // Arrange
            var assignee = new User { Id = 2, Name = "Assignee", AssignedTasks = new List<Task>() };
            var task = new Task { Id = 1, Title = "Test Task" };

            // Act
            testUser.AssignTask(task, assignee);

            // Assert
            Assert.AreEqual(assignee.Id, task.AssignedUserId);
            Assert.IsTrue(assignee.AssignedTasks.Contains(task));
        }

        [TestMethod]
        public void UpdateProfile_ValidData_ProfileUpdated()
        {
            // Arrange
            string newName = "Updated Name";
            string newEmail = "updated@example.com";

            // Act
            testUser.UpdateProfile(newName, newEmail);

            // Assert
            Assert.AreEqual(newName, testUser.Name);
            Assert.AreEqual(newEmail, testUser.Email);
        }

        [TestMethod]
        public void Login_ValidCredentials_ReturnsTrue()
        {
            // Arrange
            string email = "test@example.com";
            string password = "password123";

            // Act
            bool result = testUser.Login(email, password);

            // Assert
            Assert.IsTrue(result);
        }
    }

    [TestClass]
    public class TaskTests
    {
        private Task testTask;

        [TestInitialize]
        public void Setup()
        {
            testTask = new Task
            {
                Id = 1,
                Title = "Test Task",
                Description = "Test Description",
                Status = TaskStatus.New,
                Priority = TaskPriority.Medium
            };
        }

        [TestMethod]
        public void UpdateStatus_ValidStatus_StatusUpdated()
        {
            // Arrange
            var newStatus = TaskStatus.InProgress;
            var originalUpdateTime = testTask.UpdatedAt;

            // Act
            testTask.UpdateStatus(newStatus);

            // Assert
            Assert.AreEqual(newStatus, testTask.Status);
            Assert.IsTrue(testTask.UpdatedAt > originalUpdateTime);
        }

        [TestMethod]
        public void AddComment_ValidComment_CommentAdded()
        {
            // Arrange
            string commentText = "This is a test comment";
            int authorId = 1;
            int initialCommentCount = testTask.Comments.Count;

            // Act
            testTask.AddComment(commentText, authorId);

            // Assert
            Assert.AreEqual(initialCommentCount + 1, testTask.Comments.Count);
            var addedComment = testTask.Comments.Last();
            Assert.AreEqual(commentText, addedComment.Text);
            Assert.AreEqual(authorId, addedComment.AuthorId);
            Assert.AreEqual(testTask.Id, addedComment.TaskId);
        }

        [TestMethod]
        public void SetDueDate_ValidDate_DueDateSet()
        {
            // Arrange
            var dueDate = DateTime.Now.AddDays(7);
            var originalUpdateTime = testTask.UpdatedAt;

            // Act
            testTask.SetDueDate(dueDate);

            // Assert
            Assert.AreEqual(dueDate, testTask.DueDate);
            Assert.IsTrue(testTask.UpdatedAt > originalUpdateTime);
        }

        [TestMethod]
        public void AssignUser_ValidUserId_UserAssigned()
        {
            // Arrange
            int userId = 5;
            var originalUpdateTime = testTask.UpdatedAt;

            // Act
            testTask.AssignUser(userId);

            // Assert
            Assert.AreEqual(userId, testTask.AssignedUserId);
            Assert.IsTrue(testTask.UpdatedAt > originalUpdateTime);
        }

        [TestMethod]
        public void UpdatePriority_ValidPriority_PriorityUpdated()
        {
            // Arrange
            var newPriority = TaskPriority.High;
            var originalUpdateTime = testTask.UpdatedAt;

            // Act
            testTask.UpdatePriority(newPriority);

            // Assert
            Assert.AreEqual(newPriority, testTask.Priority);
            Assert.IsTrue(testTask.UpdatedAt > originalUpdateTime);
        }
    }

    [TestClass]
    public class ProjectTests
    {
        private Project testProject;

        [TestInitialize]
        public void Setup()
        {
            testProject = new Project
            {
                Id = 1,
                Name = "Test Project",
                Description = "Test Project Description",
                Status = ProjectStatus.Planning
            };
        }

        [TestMethod]
        public void CreateTask_ValidData_TaskCreatedAndAdded()
        {
            // Arrange
            string title = "Project Task";
            string description = "Task for project";
            int assignedUserId = 1;
            int initialTaskCount = testProject.Tasks.Count;

            // Act
            var task = testProject.CreateTask(title, description, assignedUserId);

            // Assert
            Assert.IsNotNull(task);
            Assert.AreEqual(title, task.Title);
            Assert.AreEqual(description, task.Description);
            Assert.AreEqual(testProject.Id, task.ProjectId);
            Assert.AreEqual(assignedUserId, task.AssignedUserId);
            Assert.AreEqual(TaskStatus.New, task.Status);
            Assert.AreEqual(initialTaskCount + 1, testProject.Tasks.Count);
            Assert.IsTrue(testProject.Tasks.Contains(task));
        }

        [TestMethod]
        public void AddMember_NewUser_UserAdded()
        {
            // Arrange
            var user = new User { Id = 1, Name = "Test User", Projects = new List<Project>() };
            int initialMemberCount = testProject.Members.Count;

            // Act
            testProject.AddMember(user);

            // Assert
            Assert.AreEqual(initialMemberCount + 1, testProject.Members.Count);
            Assert.IsTrue(testProject.Members.Contains(user));
            Assert.IsTrue(user.Projects.Contains(testProject));
        }

        [TestMethod]
        public void AddMember_ExistingUser_UserNotDuplicated()
        {
            // Arrange
            var user = new User { Id = 1, Name = "Test User", Projects = new List<Project>() };
            testProject.AddMember(user);
            int memberCountAfterFirstAdd = testProject.Members.Count;

            // Act
            testProject.AddMember(user); // Попытка добавить того же пользователя

            // Assert
            Assert.AreEqual(memberCountAfterFirstAdd, testProject.Members.Count);
        }

        [TestMethod]
        public void GenerateReport_WithTasks_ReturnsCorrectReport()
        {
            // Arrange
            testProject.Tasks.Add(new Task { Status = TaskStatus.Completed });
            testProject.Tasks.Add(new Task { Status = TaskStatus.InProgress });
            testProject.Tasks.Add(new Task { Status = TaskStatus.Completed });

            // Act
            var report = testProject.GenerateReport();

            // Assert
            Assert.AreEqual(testProject.Id, report.ProjectId);
            Assert.AreEqual(testProject.Name, report.ProjectName);
            Assert.AreEqual(3, report.TotalTasks);
            Assert.AreEqual(2, report.CompletedTasks);
            Assert.AreEqual(66, report.Progress); // 2/3 * 100 = 66%
        }
    }
}
