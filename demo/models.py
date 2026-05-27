from django.db import models

from redactor.fields import RedactorField


class Article(models.Model):
    title = models.CharField(max_length=250, verbose_name="Titolo")
    body = RedactorField(verbose_name="Corpo")
    summary = RedactorField(
        verbose_name="Sommario",
        redactor_options={"lang": "it", "focus": True},
        allow_file_upload=False,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Articolo"
        verbose_name_plural = "Articoli"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
