
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# Home page and add student
def home(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'add':
            Student.objects.create(
                name=request.POST.get('name'),
                age=request.POST.get('age'),
                email=request.POST.get('email'),
                gender=request.POST.get('gender')
            )

        elif action == 'update':
            student_id = request.POST.get('student_id')
            student = get_object_or_404(Student, id=student_id)

            student.name = request.POST.get('name')
            student.age = request.POST.get('age')
            student.email = request.POST.get('email')
            student.gender = request.POST.get('gender')
            student.save()

        elif action == 'delete':
            student_id = request.POST.get('student_id')
            student = get_object_or_404(Student, id=student_id)
            student.delete()

        return redirect('home')

    students = Student.objects.all()
    edit_id = request.GET.get('edit')
    edit_student = Student.objects.filter(id=edit_id).first() if edit_id else None

    return render(request, 'home.html', {
        'students': students,
        'edit_student': edit_student
    })
