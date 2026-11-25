from django.apps import AppConfig

class TaskflowDbConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'taskflow.infrastructure.db'
    label = 'taskflow_db'