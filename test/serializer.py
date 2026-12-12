from rest_framework.serializers import ModelSerializer
from .models import *


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = "__all__"



class VacansiyaSerializer(ModelSerializer):
    class Meta:
        model = Vacansiya
        fields = "__all__"
        read_only_fields = ['user', 'created_at']


class RequestSerializer(ModelSerializer):
    class Meta:
        model = Request
        fields = "__all__"
        read_only_fields = ['user']