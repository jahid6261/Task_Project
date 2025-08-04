from django.shortcuts import render
from django.http import HttpResponse
from task.forms import TaskForm, TaskModelForm
from task.models import Employee, Task, TaskDetail, Project
from datetime import date
from django.db.models import Q, Count, Max, Min, Avg
# Create your views here.

def manager_dashboard(request):
    return render(request, "dashboard/manager-dashboard.html")


def user_dashboard(request):
    return render(request, "dashboard/user-dashboard.html")

def test(request):
    return render(request,'test.html')


def create_task(request):
    employees= Employee.objects.all()
    form=TaskModelForm() # for get

    if request.method=='POST':
        form = TaskModelForm(request.POST)
        if form.is_valid():
            """ form Model form data """
            print(form)
            form.save()
            return render(request,'task_form.html',{'form':form,'message':'task added succesfully'})


            # form django model form data


            #data = form.cleaned_data
            #title= data.get('title')
            #description = data.get('description')
            #due_date= data.get('due_date')
           # assigned_to = data.get('assigned_to')

          #  task = Task.objects.create(title=title,description=description
            #                           ,due_date=due_date)
            
            # assign employees to task
            # for emp_id in assigned_to:
                # employee = Employee.objects.get(id=emp_id)
               #  task.assigned_to.add(employee)   


       # return HttpResponse('task create successfully')                                  
         
                 
            
                
    
           
    
    
    context = {'form':form} 
    return render(request,'task_form.html',context)


def view_task(request):
    task = Task.objects.all()
    return render(request,'show_task.html',{'task':task})


def view_task(request):
    projects = Project.objects.annotate(
        num_task=Count('task')).order_by('num_task')
    return render(request, "show_task.html", {"projects": projects})