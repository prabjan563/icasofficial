from django.db import models

class Notice(models.Model):
    title = models.CharField(max_length=300)
    description = models.TextField()
    date_posted = models.DateField(auto_now_add=True)
    is_important = models.BooleanField(default=False)
    file = models.FileField(upload_to='notices/', blank=True, null=True)

    class Meta:
        ordering = ['-date_posted']

    def __str__(self):
        return self.title


class Download(models.Model):
    CATEGORY_CHOICES = [
        ('form', 'Forms'),
        ('report', 'Reports'),
        ('brochure', 'Brochures'),
        ('publication', 'Publications'),
        ('other', 'Other'),
    ]
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    file = models.FileField(upload_to='downloads/')
    date_uploaded = models.DateField(auto_now_add=True)
    download_count = models.IntegerField(default=0)

    class Meta:
        ordering = ['-date_uploaded']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"