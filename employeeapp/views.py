# Create your views here.
from django.shortcuts import render,redirect
from .forms import EmployeeForm
from .models import Employee

def add_employee(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('employee_list')  
    else:
        form=EmployeeForm()
    return render(request,'employee_form.html',{'form':form})

def employee_list(request):
    employees=Employee.objects.all()
    return render(request,'employee_list.html',{'employees':employees})

#instance means the existing model object that we want to update.
#eg: if we want to update the employee with id=1, we can get the instance of that employee using Employee.objects.get(id=1) and pass it to the form as instance=employee. This way, the form will be pre-filled with the existing data of that employee, and when we submit the form, it will update that employee instead of creating a new one.



def edit_employee(request, id):
    employee=Employee.objects.get(id=id)
    if request.method=='POST':
        form=EmployeeForm(request.POST,request.FILES,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form=EmployeeForm(instance=employee)
    return render(request,'employee_form.html',{'form':form})

def delete_employee(request, id):
    employee=Employee.objects.get(id=id)
    employee.delete()
    return redirect('employee_list')