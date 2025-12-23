from django.shortcuts import render

def Student(request):
    return render(request, "student.html")

def Contact(request):
    return render(request, "contact.html")

def Teacher(request):
    return render(request, "teacher.html")

def Employee(request):
    return render(request, "employee.html")

def Dashboard(request):
    return render(request, "dashboard.html")