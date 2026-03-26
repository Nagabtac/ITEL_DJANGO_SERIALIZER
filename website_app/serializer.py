from rest_framework import serializers
from .models import Users, Profile, TodoList

class UserModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = "__all__"
    
class ProfileModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = "__all__"

class TodoListSerializer(serializers.ModelSerializer):
    class Meta:
        model = TodoList
        fields = "__all__"