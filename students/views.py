
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm



def student_list(request):
    students = Student.objects.all().order_by('-id')

    search = request.GET.get('search')

    if search:
        students = students.filter(name__icontains=search)

    total_students = Student.objects.count()

    return render(request, 'students/student_list.html', {
        'students': students,
        'total_students': total_students
    })


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Add Student'
    })


def edit_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)

        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_form.html', {
        'form': form,
        'title': 'Edit Student'
    })


def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'students/student_confirm_delete.html', {
        'student': student
    })

