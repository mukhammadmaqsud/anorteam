from django.db import models


class Project(models.Model):
    TAG_STYLE_CHOICES = [
        ('anor', 'Anor Red'),
        ('denim', 'Denim Blue'),
    ]

    title = models.CharField(max_length=120)
    category_tag = models.CharField(max_length=60)
    tag_style = models.CharField(
        max_length=10,
        choices=TAG_STYLE_CHOICES,
        default='denim',
    )
    description = models.TextField(max_length=300)
    url = models.URLField(blank=True, null=True)
    url_label = models.CharField(max_length=80, blank=True)
    footer_meta = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']

    def __str__(self) -> str:
        return self.title


class ContactLead(models.Model):
    name = models.CharField(max_length=120)
    contact = models.CharField(max_length=120)
    message = models.TextField(blank=True)
    is_contacted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f'{self.name} ({self.contact})'
