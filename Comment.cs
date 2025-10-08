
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
