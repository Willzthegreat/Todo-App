from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=400,blank=False, null=False)
    description = models.TextField(blank=False, null=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_completed = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.title