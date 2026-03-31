# filepath: views.py
# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    peoples = [
        {   "name": "Alice",
            "age": 30},
        {   "name": "Bob",
            "age": 25},
        {   "name": "Ali",
            "age": 35},
        {   "name": "Charlie",
            "age": 28}
    ]
    # for people in peoples:
    #     print(people)
    
    return render( request , "home/index.html", context = { 'peoples' : peoples , 'page' : 'Home' } )
def about(request):
    context = {'page' : 'About'}
    return render( request , "home/about.html", context = context )
def contact(request):
    context = {'page' : 'Contact'}
    return render( request , "home/contact.html", context = context )
def success_page(request):
    print("*" * 10)
    return HttpResponse("Form submitted successfully!")
