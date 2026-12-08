from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_safe
from .forms import StudentForm
from django.http import HttpResponse
# Create your views here.
from .models import Student

@require_safe
def home(request):
    from teacher.models import Teacher
    return render(request, 'home.html', {
        'student_count': Student.objects.count(),
        'teacher_count': Teacher.objects.count(),
        'course_count': Student.objects.values('course').distinct().count(),
        'recent_students': Student.objects.order_by('-pk')[:5],
    })
def about(request):
    return HttpResponse("This is the About Page for Students.")
@require_safe
def student_list(request):
    # return HttpResponse("Here is the list of students.")
    retrieve_students = Student.objects.order_by('first_name', 'last_name', 'pk')
    query = request.GET.get('q', '').strip()
    if query:
        filters = Q()
        for field in ['first_name', 'last_name', 'email', 'course']:
            filters |= Q(**{f'{field}__icontains': query})
        retrieve_students = retrieve_students.filter(filters)
    page_obj = Paginator(retrieve_students, 12).get_page(request.GET.get('page'))

    return render(request, 'student_list.html', {'students': page_obj, 'page_obj': page_obj, 'query': query})


@require_safe
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


@require_http_methods(['GET', 'POST'])
def student_create(request):
    form = StudentForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Student created successfully.')
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add student'})


@require_http_methods(['GET', 'POST'])
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST if request.method == 'POST' else None, instance=student)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully.')
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit student'})


@require_http_methods(['GET', 'POST'])
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})

