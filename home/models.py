from django.db import models

# Create your models here.
from django.db import models
# ways of creating object of models in terminal
# ways to read object : Car.objects.all() ,
#  Car.objects.filter(speed=50) , Car.objects.get(id=1) , 
# Car.objects.exclude(speed=50) , Car.objects.order_by('speed') , 
# Car.objects.order_by('-speed') , Car.objects.values('car_name') , 
# Car.objects.values_list('car_name') , Car.objects.values_list('car_name',
#  flat=True) , Car.objects.distinct() , Car.objects.count() , Car.objects.first() , 
# Car.objects.last() , Car.objects.exists() , Car.objects.aggregate(Avg('speed')) , 
# Car.objects.aggregate(Max('speed')) , Car.objects.aggregate(Min('speed')) , 
#   Car.objects.aggregate(Sum('speed')) , Car.objects.aggregate(Count('speed'))
# ways to update object : Car.objects.filter(id=1).update(speed=100) , Car.objects.get(id=1).speed = 100 ,
#  Car.objects.get(id=1).save() , Car.objects.filter(id=1).update(speed=100) , 
# Car.objects.get(id=1).speed = 100 , Car.objects.get(id=1).save() 
# ways to delete object : Car.objects.filter(id=1).delete() , Car.objects.get(id=1).delete() , Car.objects.filter(id=1).delete() , Car.objects.get(id=1).delete()
# Create your models here.
class Student(models.Model):
    id = models.AutoField(primary_key=True) #This field will automatically increment and serve as the primary key
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=18)
    email = models.EmailField(unique=True, null=True, blank=True)
    address = models.ImageField(upload_to='student_images/', null=True, blank=True )
    image = models.ImageField(upload_to='student_images/', null=True, blank=True )
    file = models.FileField(upload_to='student_files/', null=True, blank=True )
    def __str__(self):
        return self.name


class cae(models.Model):
    car_name = models.CharField(max_length=100)
    speed = models.IntegerField(default=50)

    def __str__(self):
        return self.car_name
