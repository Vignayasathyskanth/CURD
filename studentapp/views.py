from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Student

def register(request):

    if request.method == "POST":

        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            phoneno=request.POST['phoneno'],
            password=request.POST['password']
        )

        return redirect('display')

    return render(request, 'register.html')


def display(request):

    students = Student.objects.all()

    return render(
        request,
        'display.html',
        {'students': students}
    )


def delete(request, id):

    Student.objects.get(id=id).delete()

    return redirect('display')
