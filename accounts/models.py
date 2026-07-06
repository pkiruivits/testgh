from django.db import models


class Farmer(models.Model):
    GENDER_CHOICES = [("M", "Male"), ("F", "Female"), ("O", "Other")]

    first_name   = models.CharField(max_length=100)
    last_name    = models.CharField(max_length=100)
    phone        = models.CharField(max_length=20, blank=True)
    email        = models.EmailField(blank=True)
    gender       = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)

    region       = models.CharField(max_length=100, blank=True)
    district     = models.CharField(max_length=100, blank=True)
    village      = models.CharField(max_length=100, blank=True)

    farm_name    = models.CharField(max_length=150, blank=True)
    farm_size    = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    crop         = models.CharField(max_length=100, blank=True)

    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
