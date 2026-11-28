from django.db import models


class Note(models.Model):
    """Represents a sticky note stored in NoteSpace."""

    COLOUR_CHOICES = [
        ("yellow", "Yellow"),
        ("pink", "Pink"),
        ("blue", "Blue"),
        ("green", "Green"),
        ("purple", "Purple"),
    ]

    title = models.CharField(max_length=100)
    content = models.TextField()
    colour = models.CharField(
        max_length=10,
        choices=COLOUR_CHOICES,
        default="yellow",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
