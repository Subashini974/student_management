from django.shortcuts import render,get_object_or_404,redirect
from django.http import HttpResponse
from .forms import StudentForm
from .models import Student
# Create your views here.


def home(request):
    return render(request, 'home.html')

def student_list(request):
    return render(request, 'student_list.html')   # make sure this template exists

def add_student(request):
    return render(request, 'add_student.html')

def about_page(request):
    return render(request, 'about.html')

def contact_page(request):
    return render(request, 'contact.html')

def settings_page(request):
    return render(request, 'setting.html')

# All Students Page
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

# Add Student Page
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
      
    return render(request, 'add_student.html', {'form': form})

def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'add_student.html', {'form': form})
    # same template use pannalam

# ✅ Delete
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'delete_confirm.html', {'student': student})

