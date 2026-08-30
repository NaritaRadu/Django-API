from django.db import models

# Create your models here.
class Note(models.Model):
    title=models.CharField(max_length=200)
    body=models.TextField(default="")
    created_at=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Title:{self.title} Body:{self.body}"