from django.db import models
from django.utils.crypto import get_random_string

class ShortURL(models.Model):
    original_url=models.URLField()
    short_code=models.CharField(max_length=10,unique=True,blank=True)
    visits=models.PositiveIntegerField(default=0)
    def save(self,*a,**k):
        if not self.short_code:
            self.short_code=get_random_string(6)
        super().save(*a,**k)