from django.db import models

LEVELS = [
    ("L1", "Level 1"),
    ("L2", "Level 2"),
    ("L3", "Level 3"),
    ("L4", "Level 4"),
    ("L5", "Level 5"),
    ("L6", "Level 6"),
]

GENDERS = [
    ("M", "Male"),
    ("F", "Female"),
]

class Teacher(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    hours = models.IntegerField()
    level = models.CharField(max_length=10, choices=LEVELS, default="L1")
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name="courses")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    id = models.CharField(max_length=100, primary_key=True)
    phone = models.CharField(max_length=20)
    image = models.ImageField(upload_to="students/", null=True, blank=True)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDERS, default="M")
    address = models.TextField()
    level = models.CharField(max_length=10, choices=LEVELS, default="L1")
    courses = models.ManyToManyField(Course, through="Enrollment", blank=True, related_name="students")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.id

class Enrollment(models.Model):
    id = models.AutoField(primary_key=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="enrollments")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="enrollments")
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("student", "course")

    def __str__(self):
        return f"{self.student.id} -> {self.course.name}"