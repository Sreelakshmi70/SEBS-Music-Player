from django.db import models


class Song(models.Model):

    LANGUAGE_CHOICES = [
        ('English', 'English'),
        ('Malayalam', 'Malayalam'),
        ('Hindi', 'Hindi'),
        ('Tamil', 'Tamil'),
        ('Telugu', 'Telugu'),
    ]

    title = models.CharField(max_length=100)

    singer = models.CharField(max_length=100)




    language = models.CharField(
        max_length=20,
        choices=LANGUAGE_CHOICES
    )

    image = models.ImageField(
        upload_to='song_images/'
    )

    audio = models.FileField(
        upload_to='songs/'
    )

    liked = models.BooleanField(default=False)

    def __str__(self):
        return self.title