from django.db import models

# Create your models here.


class Note(models.Model):
    title = models.CharField(max_length=40)
    content = models.TextField(max_length=250)
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
