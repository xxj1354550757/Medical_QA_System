from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=255, unique=True)
    password = models.CharField(max_length=255)  # 注意：实际项目中不应该直接存储明文密码

    def __str__(self):
        return self.username