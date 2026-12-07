from django.db import models



class TaskModel(models.Model):
    id = models.UUIDField(primary_key=True, editable=False)
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True, default='')
    status = models.CharField(max_length=32, db_index=True)
    priority = models.CharField(max_length=32)
    assignee_id = models.IntegerField(null=True, blank=True, db_index=True)
    created_at = models.DateTimeField()
    updated_at = models.DateTimeField()

    class Meta:
        db_table = 'tasks'
        ordering = ('-created_at',)

    def __str__(self):
        return f"{self.title} ({self.status})"