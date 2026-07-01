from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskViewsTests(TestCase):
    def test_task_list_page_loads(self):
        response = self.client.get(reverse("task_list"))
        self.assertEqual(response.status_code, 200)

    def test_toggle_task_status(self):
        task = Task.objects.create(title="Write tests")

        response = self.client.post(reverse("task_toggle", args=[task.pk]))

        task.refresh_from_db()
        self.assertRedirects(response, reverse("task_list"))
        self.assertTrue(task.is_completed)

# Create your tests here.
