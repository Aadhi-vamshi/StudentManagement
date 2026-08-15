from django.shortcuts import render,redirect
from django.contrib import messages
from .models import Student
def home(request):
    total_students = Student.objects.count()
    male_students = Student.objects.filter(gender='Male').count()
    female_students = Student.objects.filter(gender='Female').count()
    python_full_stack = Student.objects.filter(course='Python Full Stack').count()
    django_students = Student.objects.filter(course='Django').count()
    java_students = Student.objects.filter(course='Java').count()
    data_science_students = Student.objects.filter(course='Data Science').count()
    return render(request, "home.html", {
    'total_students': total_students,
    'male_students': male_students,
    'female_students': female_students,
    'python_full_stack': python_full_stack,
    'django_students': django_students,
    'java_students': java_students,
    'data_science_students': data_science_students,
})

def students(request):
    search = request.GET.get('search', '')
    course = request.GET.get('course', '')
    students = Student.objects.all()
    if search:
        students = students.filter(
            first_name__icontains=search
        ) | students.filter(
            last_name__icontains=search
        ) | students.filter(
            student_id__icontains=search
        ) | students.filter(
            email_id__icontains=search
        )
    if course:
        students = students.filter(course=course)
    return render(request, "students.html", {
        'students': students,
        'search': search,
        'course': course
    })

def add_student(request):
    if request.method=='POST':
        student_id=request.POST['student_id']
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        email_id=request.POST['email_id']
        phone_no=request.POST['phone_no']
        gender=request.POST['gender']
        date_ofbirth=request.POST['date_ofbirth']
        course=request.POST['course']
        admission_date=request.POST['admission_date']
        adress_info=request.POST['adress_info']
        
        Student.objects.create(
            student_id=student_id,
            first_name=first_name,
            last_name=last_name,
            email_id=email_id,
            phone_no=phone_no,
            gender=gender,
            date_ofbirth=date_ofbirth,
            course=course,
            admission_date=admission_date,
            adress_info=adress_info,
        )
        messages.success(request, 'Student added successfully!')
        return redirect('/students/')
    return render(request, "add_students.html") 

def edit_student(request, student_id):
    student=Student.objects.get(id=student_id)
    if request.method=='POST':
        student.student_id=request.POST['student_id']
        student.first_name=request.POST['first_name']
        student.last_name=request.POST['last_name']
        student.email_id=request.POST['email_id']
        student.phone_no=request.POST['phone_no']
        student.gender=request.POST['gender']
        student.date_ofbirth = request.POST['date_ofbirth']
        student.course=request.POST['course']
        student.admission_date=request.POST['admission_date']
        student.adress_info=request.POST['adress_info']
        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('/students/')
    return render (request,"edit_student.html",{
        'students':student
    })

def delete_student(request, student_id):
    student=Student.objects.get(id=student_id)
    if request.method=='POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('/students/')
    return render(request,"delete_student.html",{
        'students':student
    })

