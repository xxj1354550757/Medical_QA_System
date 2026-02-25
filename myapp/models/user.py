from django.db import models

class User(models.Model):
    id = models.CharField(max_length=3, primary_key=True)
    account = models.CharField(max_length=50, unique=True)
    pwd = models.CharField(max_length=256)
    uname = models.CharField(max_length=256)
    status = models.IntegerField(default=1)
    sex = models.CharField(max_length=256)

    def __str__(self):
        return self.account

    class Meta:
        db_table = 'users'  # 指定表名为 'user'