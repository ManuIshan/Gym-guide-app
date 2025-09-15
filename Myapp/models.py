from django.db import models


# Create your models here.
class Login(models.Model):
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    type = models.CharField(max_length=100)


class Trainer(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    qualification = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    age = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    experience = models.CharField(max_length=100)


class Serviceplan(models.Model):
    Splan = models.CharField(max_length=100)
    duration = models.CharField(max_length=100,default='')
    amount = models.CharField(max_length=100,default='')


class User(models.Model):
    LOGIN = models.ForeignKey(Login, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    phoneno = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    photo = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)


class Complaint(models.Model):
    complaint = models.CharField(max_length=100)
    date = models.DateField()
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    reply = models.CharField(max_length=100)
    status = models.CharField(max_length=100, default="")


class Review(models.Model):
    review = models.CharField(max_length=100, default="")
    date = models.DateField()
    USER = models.ForeignKey(User, on_delete=models.CASCADE)


class Assignslot(models.Model):
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    fromtime = models.CharField(max_length=100)
    totime = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)


class Workoutvideos(models.Model):
    workoutname = models.CharField(max_length=100)
    video = models.CharField(max_length=100)


class Rules(models.Model):
    description = models.CharField(max_length=100)


class Tips(models.Model):
    tips = models.CharField(max_length=100)
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE)


class Chat(models.Model):
    FROM = models.ForeignKey(Login,on_delete=models.CASCADE,related_name='fid',default='')
    TO = models.ForeignKey(Login,on_delete=models.CASCADE,related_name='tid',default='')
    message = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)


class Session (models.Model):
    video = models.CharField(max_length=100)
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    session= models.CharField(max_length=500)
    about= models.CharField(max_length=100)


class Workoutplan(models.Model):
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    plan = models.CharField(max_length=100)
    SERVICEPLAN = models.ForeignKey(Serviceplan, on_delete=models.CASCADE)
    photo = models.CharField(max_length=100)
    description = models.CharField(max_length=100)


class Request(models.Model):
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE)
    USER = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=100)
    date = models.DateField(auto_now_add=True)


class Progress (models.Model):
    USER = models.ForeignKey(User,on_delete=models.CASCADE)
    date = models.DateField()
    description = models.CharField(max_length=100)



class Dietplan(models.Model):
    SERVICEPLAN = models.ForeignKey(Serviceplan, on_delete=models.CASCADE,default='')
    TRAINER = models.ForeignKey(Trainer, on_delete=models.CASCADE,default='')
    Days = models.CharField(max_length=100)
    Session = models.CharField(max_length=100)
    diets = models.CharField(max_length=500)


class Etiquette(models.Model):
    Description = models.CharField(max_length=500)
