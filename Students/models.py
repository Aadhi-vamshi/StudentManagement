from django.db import models
class Student(models.Model):
    student_id=models.CharField(max_length=20,unique=True)
    first_name=models.CharField(max_length=20)
    last_name=models.CharField(max_length=20)
    email_id=models.EmailField(max_length=40)
    phone_no=models.CharField(max_length=15)
    gender=models.CharField(max_length=10)
    date_ofbirth=models.DateField()
    course=models.CharField(max_length=20)
    admission_date=models.DateField()
    adress_info=models.TextField()
    def __str__(self):
        return self.first_name + " " + self.last_name