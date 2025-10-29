from rest_framework import serializers
from .models import Course, Student, Enrollment


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'instructor_name', 'available_slots']


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'email']


class EnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'enrolled_on']

    def validate(self, data):
        student = data['student']
        course = data['course']

        if Enrollment.objects.filter(student=student, course=course).exists():
            raise serializers.ValidationError("Student already enrolled in this course.")

        if course.available_slots <= 0:
            raise serializers.ValidationError("No slots available for this course.")

        return data

    def create(self, validated_data):
        course = validated_data['course']
        course.available_slots -= 1
        course.save()
        return super().create(validated_data)
    
    