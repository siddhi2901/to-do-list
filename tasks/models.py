from django.db import models
from django.urls import reverse


class Task(models.Model):
    """Represents a single to-do item in the application."""

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    due_date = models.DateField(blank=True, null=True)

    class Meta:
        ordering = ["is_completed", "-created_at"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        # After creating or editing a task, we send the user back to the list page.
        return reverse("task_list")

# Create your models here.
