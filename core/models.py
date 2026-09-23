from django.db import models


class Plot(models.Model):
    location = models.CharField(max_length=100)
    size_sqft = models.CharField(max_length=40)
    price = models.PositiveIntegerField(help_text="Price in rupees")

    def __str__(self):
        return f"{self.location} ({self.size_sqft})"


class InteriorDesign(models.Model):
    name = models.CharField(max_length=100)
    style = models.CharField(max_length=60)
    price = models.PositiveIntegerField(help_text="Package price in rupees")
    swatch_hex = models.CharField(max_length=7, default="#1F4D3D")
    rating = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return self.name

    @property
    def stars(self):
        return "★" * self.rating


class ContactMessage(models.Model):
    phone = models.CharField(max_length=30)
    project = models.CharField(max_length=120)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.subject} — {self.phone}"

    class Meta:
        ordering = ["-created_at"]
