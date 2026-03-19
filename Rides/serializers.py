from django.contrib.auth.models import User
from rest_framework import serializers
from Rides.models import RideDb

class UserSerializer(serializers.ModelSerializer):
    role = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'role']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        role = validated_data.pop('role')  # extract role

        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )

        # Store role in first_name (simple hack)
        user.first_name = role
        user.save()

        return user
    
class RideSerializer(serializers.ModelSerializer):
    class Meta:
        model = RideDb
        fields = '__all__'
        read_only_fields = ['rider']