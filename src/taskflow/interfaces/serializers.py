from rest_framework import serializers


class TaskCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=120)
    description = serializers.CharField(required=False, allow_blank=True, default="")
    priority = serializers.CharField(required=False, default="medium")
    assignee_id = serializers.IntegerField(
        required=False,
        allow_null=True,
        default=None,
    )


class TaskStatusSerializer(serializers.Serializer):
    status = serializers.CharField()


class TaskAssignSerializer(serializers.Serializer):
    assignee_id = serializers.IntegerField()


class TaskResponseSerializer(serializers.Serializer):
    id = serializers.UUIDField()
    title = serializers.CharField()
    description = serializers.CharField()
    status = serializers.CharField()
    priority = serializers.CharField()
    assignee_id = serializers.IntegerField(allow_null=True)
    created_at = serializers.DateTimeField()
    updated_at = serializers.DateTimeField()
