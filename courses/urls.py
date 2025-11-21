from django.urls import path
from .views import (
    CourseListCreate, LessonListCreate, EnrollStudent
)

urlpatterns = [
    path("courses/", CourseListCreate.as_view()),
    path("courses/<int:course_id>/lessons/", LessonListCreate.as_view()),
    path("courses/<int:course_id>/enroll/", EnrollStudent.as_view()),
]
