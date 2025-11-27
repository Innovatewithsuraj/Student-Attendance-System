from django.shortcuts import render,redirect
from .models import Student, Attendance
from datetime import date
# Create your views here.
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        roll = request.POST['roll']
        class_name = request.POST['class']
        Student.objects.create(name=name, roll=roll, class_name=class_name)
        return redirect('mark_attendance')
    return render(request, 'add_student.html')

def mark_attendance(request):
    students = Student.objects.all()
    if request.method == "POST":
        student_id = request.POST['student']
        status = request.POST['status']
        student = Student.objects.get(id=student_id)
        Attendance.objects.create(student=student, date=date.today(), status=status)
        return redirect('view_attendance')
    return render(request, 'mark_attendance.html', {'students': students})

def view_attendance(request):
    records = Attendance.objects.all()
    return render(request, 'view_attendance.html', {'records': records})
