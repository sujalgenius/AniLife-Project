from django.db import models

# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name

class Manhwa(models.Model):
    class PublicationStatus(models.TextChoices):
        ONGOING = "ONGOING", "Ongoing"
        COMPLETED = "COMPLETED", "Completed"
        HIATUS = "HIATUS", "Hiatus"
        CANCELLED = "CANCELLED", "Cancelled"

    title = models.CharField(max_length=200, unique=True)
    alternative_title = models.CharField(max_length=200, blank=True)
    author = models.CharField(max_length=200, blank=True)
    artist = models.CharField(max_length=200, blank=True)
    synopsis = models.TextField(max_length=2000, blank=True)

    publication_status = models.CharField(
        max_length=20,
        choices=PublicationStatus.choices,
        default=PublicationStatus.ONGOING
    )

    release_year = models.PositiveSmallIntegerField(null=True, blank=True)
    genres = models.ManyToManyField(
        Genre,
        related_name="manhwa",
        blank = True
    )

    cover_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title


    