from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class CustomUser(AbstractUser):
    email=models.EmailField(unique=True,verbose_name='Email pochta')

    def __str__(self) -> str:
        return self.username
    
class Todo(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,related_name='todos',verbose_name='Foydalanuvchi')
    title=models.CharField(max_length=255,verbose_name='Vazifa nomi')   
    description=models.TextField(verbose_name='Vazifa tavsifi',blank=True,null=True)
    is_completed=models.BooleanField(default=False,verbose_name='Bajarildimi?')
    created_at=models.DateTimeField(auto_now_add=True,verbose_name="Yaratilgan vaqt")
    updated_at=models.DateTimeField(auto_now=True,verbose_name='Yangilangan vaqt')

    class Meta:
        ordering=['-created_at'] 

    def __str__(self) -> str:
        return f"{self.title}-{self.user.username}"     