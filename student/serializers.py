from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Student, Course, Teacher, Enrollment

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, style={'input_type': 'password'})

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password']
        )
        return user

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class CourseSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.name', read_only=True)
    
    class Meta:
        model = Course
        fields = '__all__'

class StudentSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(required=False, allow_null=True)

    class Meta:
        model = Student
        fields = '__all__'

class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = '__all__'

    def validate(self, data):
        student = data.get('student')
        course = data.get('course')

        if student.level != course.level:
            raise serializers.ValidationError(
                {"error": f"Cannot enroll! Student level ({student.level}) does not match Course level ({course.level})."}
            )

        if course.teacher is None:
            raise serializers.ValidationError(
                {"error": f"Cannot enroll! The course '{course.name}' does not have an assigned teacher yet."}
            )

        return data