from rest_framework import serializers
from .models import User, Complaint, Department, ResolutionProof

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'is_authority', 'password')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class ComplaintSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    department_name = serializers.ReadOnlyField(source='department.name')
    
    class Meta:
        model = Complaint
        fields = '__all__'
        read_only_fields = ('user', 'yolo_verified', 'yolo_labels', 'sentiment_score', 'urgency_tag', 'priority_score', 'votes')

class ResolutionProofSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResolutionProof
        fields = '__all__'
