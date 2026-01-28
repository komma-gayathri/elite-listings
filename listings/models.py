from django.db import models

class PropertyListing(models.Model):
    title = models.CharField(max_length=200, default="")
    description = models.TextField(default="")
    
    price = models.PositiveIntegerField(default=100000)
    
    image = models.ImageField(
        upload_to='images/',
        null=True,
        blank=True
    )

    listed_date = models.DateTimeField(auto_now_add=True)

    location = models.CharField(max_length=100, default="")
    bedrooms = models.PositiveIntegerField(default=0)
    bathrooms = models.PositiveIntegerField(default=0)
    area = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title


