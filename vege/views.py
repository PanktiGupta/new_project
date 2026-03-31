from urllib import request

from django.shortcuts import render, redirect

from vege.seed import generate_report_card
from .models import *
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, Sum
# from django.contrib.auth import get_user_model
# User = get_user_model()

# Create your views here.

@login_required(login_url='/login/')
def receipes(request):
    if request.method == 'POST':
        data = request.POST
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')
        # print(receipe_name)
        # print(receipe_description)
        # print(receipe_image)
        Receipe.objects.create(
            receipe_name = receipe_name,
            receipe_description = receipe_description,
            receipe_image = receipe_image
        )
        return redirect('/receipes')
    queryset = Receipe.objects.all()
    if(request.GET.get('search')):
        #print(request.GET.get('search'))        
        queryset = queryset.filter(receipe_name__icontains=request.GET.get('search'))   



    context = {
        'receipes': queryset
    }
    return render(request, 'receipes.html', context)
def delete_receipe(request, id):
    #print(id)
    queryset = Receipe.objects.get(id=id)
    queryset.delete()
    return redirect('/receipes')
def update_receipe(request, id):
    queryset = Receipe.objects.get(id=id)
    if request.method == 'POST':
        data = request.POST
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')
        # print(receipe_name)
        # print(receipe_description)
        # print(receipe_image)
        queryset.receipe_name = receipe_name
        queryset.receipe_description = receipe_description
        if receipe_image:
            queryset.receipe_image = receipe_image
        queryset.save()
        return redirect('/receipes')
    context = {
        'receipe': queryset
    }
    return render(request, 'update_receipes.html', context)
def login_page(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        password = data.get('password')
        # user = User.objects.filter(username=username).exists()
        # if user:
        #     user = User.objects.filter(username=username).first()
        #     if user.check_password(password):
        #         messages.success(request, "Login successful")
        #         return redirect('/receipes/')
        #     else:
        #         messages.error(request, "Invalid password")
        #         return redirect('/login/')
        # else:
        #     messages.error(request, "User does not exist")
        #     return redirect('/login/')
        if not User.objects.filter(username=username).exists():
            messages.error(request, "User does not exist")
            return redirect('/login/')
        user = authenticate(request, username=username, password=password)
        if user is None:
            messages.error(request, "Invalid credentials")
            return redirect('/login/')
        else:
            login(request, user)
            messages.success(request, "Login successful")
            return redirect('/receipes/')
        
    return render(request, 'login.html')
def register_page(request):
    if request.method == 'POST':
        data = request.POST
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        confirm_password = data.get('confirm_password')
        # if password != confirm_password:
        #     return HttpResponse("Passwords do not match")
        # if User.objects.filter(username=username).exists():
        #     return HttpResponse("Username already exists")
        # if User.objects.filter(email=email).exists():
            # return HttpResponse("Email already exists")
        user = User.objects.filter(username=username).first()
        if user:
            messages.error(request, "Username already exists")
            return redirect('/register/')
        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('/register/')   
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return redirect('/register/')
        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully")
        return redirect('/register/')
    return render(request, 'register.html')
def logout_page(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('/login/')

# def get_students(request):
#     queryset = Student.objects.all()
#     ranks = Student.objects.annotate(total_marks = Sum('subjectmarks__marks')).order_by('-total_marks')
#     print(ranks)
#     # queryset = Student.objects.annotate(total_marks = Sum('subjectmarks__marks'))
#     if request.GET.get('search'):
#         search = request.GET.get('search')
#         queryset = queryset.filter(
#             Q(student_name__icontains = search) |
#             Q(department__department__icontains = search) |
#             Q(student_id__student_id__icontains = search ) |
#             Q(student_email__icontains = search ) |
#             Q(student_age__icontains = search )
#              )
#     queryset = queryset.order_by('total_marks','student_age')
#     paginator = Paginator(queryset, 25)  # Show 25 contacts per page.

#     page_number = request.GET.get("page",1)
#     page_obj = paginator.get_page(page_number)
#     print(page_obj) 
#     return render(request, 'report/students.html',{'queryset': page_obj})
def get_students(request):
    queryset = Student.objects.annotate(
        total_marks=Sum('subjectmarks__marks')
    )
    ranks = queryset.order_by('-total_marks')
    print(ranks)
    for rank in ranks:
        print(rank.student_name, rank.total_marks)  # type: ignore[attr-defined]
       
    if request.GET.get('search'):
        search = request.GET.get('search')
        queryset = queryset.filter(
            Q(student_name__icontains=search) |
            Q(department__department__icontains=search) |
            Q(student_id__student_id__icontains=search) |
            Q(student_email__icontains=search) |
            Q(student_age__icontains=search)
        )

    queryset = queryset.order_by('-total_marks', 'student_age')

    paginator = Paginator(queryset, 25)
    page_number = request.GET.get("page", 1)
    page_obj = paginator.get_page(page_number)

    return render(request, 'report/students.html', {'queryset': page_obj})
# def see_marks(request, student_id):
#     queryset = SubjectMarks.objects.filter(student__student_id__student_id = student_id)
#     # double time student_id because of the relation in the model as student
#     # is fk of subject marks and student_id is one to one field of student and 
#     # we are filtering with student_id of student_id model
#     total_marks = queryset.aggregate(total_marks = Sum('marks'))
#     print(total_marks)
#     current_rank = -1 
#     ranks = queryset.order_by('-total_marks')
#     print(ranks)
#     i=1
#     for rank in ranks:
#         if student_id == rank.student.student_id.student_id:
#             current_rank = i
#             break
#         i+=1
#     print(current_rank) 
#     return render(request , 'report/see_marks.html',{'queryset': queryset, 'total_marks': total_marks , 'current_rank': current_rank})
def see_marks(request, student_id):
    # generate_report_card()
    queryset = SubjectMarks.objects.filter(
        student__student_id__student_id=student_id
    )

    total_marks = queryset.aggregate(total_marks = Sum('marks'))
    # print(total_marks)
    # #  Ranking based on Student, NOT SubjectMarks
    # ranks = Student.objects.annotate(
    #     total_marks=Sum('subjectmarks__marks')
    # ).order_by('-total_marks')

    # current_rank = 1
    # for student in ranks:
    #     if student.student_id.student_id == student_id:
    #         break
    #     current_rank += 1

    return render(request, 'report/see_marks.html', {
        'queryset': queryset,
        'total_marks': total_marks
        
    })




