from django.db import models

# Create your models here.
class product(models.Model):
    pId=models.IntegerField(null=True)
    productImg=models.CharField(max_length=1)
    productName=models.CharField()
    productPrice=models.FloatField()

class cart(models.Model):
    pId=models.IntegerField(null=True)
    productImg=models.CharField(max_length=1)
    productName=models.CharField()
    productQuan=models.IntegerField(default=1)
    productPrice=models.FloatField()

    @property
    def totalPrice(self):
        return self.productQuan*self.productPrice