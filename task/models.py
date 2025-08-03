from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=150)
    email= models.EmailField(max_length=250,unique = True)
    def __str__(self):
        return self.name
class Task(models.Model):
    project = models.ForeignKey('Project', on_delete=models.CASCADE, default=1)
    assigned_to = models.ManyToManyField(Employee) 


 
    title = models.CharField(max_length=250 )
    description = models.TextField()
    due_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # one to one 
    #one to many
    # many to many

class TaskDetail(models.Model):
    HIGH='H'
    MEDIUM='M'
    LOW='L'
    PRIORTY_OPTIONS =(
        (HIGH,'High'),
        (MEDIUM, 'meduim'),
        (LOW,'low')
    )

    task= models.OneToOneField(Task,on_delete=models.CASCADE)
    assigned_to = models.CharField(max_length=250)
    priority=models.CharField(
        max_length=1,choices=PRIORTY_OPTIONS,default=LOW
    )


class Project(models.Model) :
    name = models.CharField(max_length=250)
    start_date= models.DateField()   