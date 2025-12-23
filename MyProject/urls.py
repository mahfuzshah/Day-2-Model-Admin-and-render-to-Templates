
from django.contrib import admin
from django.urls import path
from MyApp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student', Student, name='student'),
    path('contact', Contact, name='contact'),
    path('teacher', Teacher, name='teacher'),
    path('employee', Employee, name='employee'),
    path('', Dashboard, name='dashboard'),
]
