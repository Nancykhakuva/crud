
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee  

# Create your views here.
def index(request):
   return render(request, 'index.html')


def about(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        gender=request.POST.get('gender')
        position=request.POST.get('position')
        department=request.POST.get('department')
        contact_email=request.POST.get('contact_email')
        hire_date=request.POST.get('hire_date')

        Employee.objects.create(name=name,gender=gender,position=position,
                               department=department,contact_email=contact_email,hire_date=hire_date)
        return redirect('admin')
   
    return render(request, 'index.html')
def delete_item(request,id):
    employee=get_object_or_404(Employee,id=id)
    employee.delete()
    return redirect('admin')

def update(request,id):
    employee=get_object_or_404(Employee,id=id)
    if request.method == 'POST':
        employee.name=request.POST['name']
        employee.gender=request.POST['gender']
        employee.position=request.POST['position']
        employee.department=request.POST['department']
        employee.contact_email=request.POST['contact_email']
        employee.hire_date=request.POST['hire_date']
        employee.save()
        return redirect('admin')
    return render(request, 'update.html',{'employee':employee})


