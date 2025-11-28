from rest_framework import serializers
from .models import UserData , Questions 

class userdataserilizer(serializers.ModelSerializer):
    class Meta:
        model = UserData
        fields = '__all__'