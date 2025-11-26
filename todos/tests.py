from django.test import TestCase
from django.urls import reverse
from .models import Todo

class TodoModelTest(TestCase):
    def test_todo_creation(self):
        """Test that a Todo object is created correctly with default values."""
        todo = Todo.objects.create(title="Test Task")
        self.assertEqual(todo.title, "Test Task")
        self.assertFalse(todo.is_resolved)  # Should be False by default
        self.assertEqual(str(todo), "Test Task")

class TodoViewTest(TestCase):
    def setUp(self):
        """Create a sample task before every test method."""
        self.todo = Todo.objects.create(title="Initial Task", is_resolved=False)

    def test_list_view(self):
        """Test that the homepage loads and displays the task."""
        response = self.client.get(reverse('todo-list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Initial Task")
        self.assertTemplateUsed(response, 'todos/todo_list.html')

    def test_create_view(self):
        """Test creating a new task."""
        response = self.client.post(reverse('todo-create'), {
            'title': 'New Task',
            'description': 'Test Description',
            'due_date': '' # Optional
        })
        # Should redirect to list after success
        self.assertEqual(response.status_code, 302) 
        self.assertEqual(Todo.objects.count(), 2) # Initial + New

    def test_update_view(self):
        """Test editing a task."""
        response = self.client.post(reverse('todo-update', args=[self.todo.pk]), {
            'title': 'Updated Title',
            'description': 'Updated Description',
            'is_resolved': False
        })
        self.assertEqual(response.status_code, 302)
        
        # Refresh from DB
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated Title')

    def test_toggle_status_view(self):
        """Test the resolve/unresolve toggle button."""
        # It was False in setUp, toggling should make it True
        response = self.client.post(reverse('todo-toggle', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302) # Redirects back to list
        
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.is_resolved)

    def test_delete_view(self):
        """Test deleting a task."""
        response = self.client.post(reverse('todo-delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Todo.objects.count(), 0)