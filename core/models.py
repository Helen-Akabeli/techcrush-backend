from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=200, blank=True) # Added blank=True
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Check if title is empty or just whitespace
        if not self.title and self.description:
            # Slice the description from index 0 to 15
            self.title = self.description[:15]
        
        # Call the "real" save() method
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title