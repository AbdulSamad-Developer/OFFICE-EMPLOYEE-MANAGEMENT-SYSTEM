
from django.db.models import Q
from django.shortcuts import render, HttpResponse
from .models import Employee, Department, Role
from datetime import datetime

def index(request):
    return render(request,"index.html")
def allemp(request):
    emps = Employee.objects.all()
    context = {
        'emps':emps
    }
    print(context)
    return render(request,"allemp.html", context)


def addemp(request):
    if request.method == 'POST':
        fst_name = request.POST['fst_name']
        lst_name = request.POST['lst_name']
        salary = int(request.POST['salary'])
        dept_id = request.POST['dept']
        role_id = request.POST['role']
        bonus = int(request.POST['bonus'])
        phone = int(request.POST['phone'])

        # ForeignKey relations
        dept = Department.objects.get(id=dept_id)
        role = Role.objects.get(id=role_id)

        # Create new employee
        new_emp = Employee(
            fst_name=fst_name,
            lst_name=lst_name,
            salary=salary,
            dept=dept,
            bonus=bonus,
            phone=phone,
            role=role,
            hire_date=datetime.now()
        )
        new_emp.save()
        return HttpResponse("✅ Employee Added Successfully!")

    elif request.method == 'GET':
        depts = Department.objects.all()
        roles = Role.objects.all()
        return render(request, "addemp.html", {'depts': depts, 'roles': roles})

    else:
        return HttpResponse("❌ An Exception Occurred! Employee Not Added.")

def removeemp(request, emp_id=0):
    if emp_id:
        try:
            EmpToBeRemoved = Employee.objects.get(id=emp_id)
            EmpToBeRemoved.delete()
            return HttpResponse("Employee Removed Successfully...")
        except:
            return HttpResponse("Please Enter A Valid EMP ID")
    emps = Employee.objects.all()
    context = {
        'emps':emps
    }
    return render(request,"removeemp.html", context)
    return render(request,"removeemp.html", context)
def filteremp(request):
    if request.method == "POST":
        name = request.POST["name"]
        dept = request.POST["dept"]
        role = request.POST["role"]
        emps = Employee.objects.all()
        if name:
            emps = emps.filter(Q(fst_name__icontains = name)| Q(lst_name__icontains = name))
        if dept:
            emps = emps.filter(Q(dept__name__icontains = dept))
        if role:
            emps = emps.filter(Q(role__name__icontains = role))
        context = {
            "emps":emps
        }
        return render(request, "allemp.html", context)
    elif request.method =='GET':
        return render(request,"filteremp.html")
    else:
        return HttpResponse('An Exception Occurred!')