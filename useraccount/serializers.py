from rest_framework import serializers

from . import models


class UserSerializer(serializers.ModelSerializer):
    """Public representation of a user. Never exposes credentials or permission flags."""

    class Meta:
        model = models.User
        fields = (
            'id', 'username', 'first_name', 'last_name', 'email', 'phone', 'birthday',
            'is_teacher', 'is_student', 'is_headdep',
        )
        read_only_fields = fields
