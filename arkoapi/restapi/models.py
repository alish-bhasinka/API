from django.db import models

class Color(models.Model):
    color_name = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.color_name

class Stds(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    # Properly defined ForeignKey without default string
    bgcolor = models.ForeignKey(Color, on_delete=models.CASCADE, null=True, blank=True,related_name="color")    
