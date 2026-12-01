from django.db import models

NATIONALITY_CHOICES = (
    ("USA", "Estados Unidos"),
    ("BRAZIL", "Brasil"),
)

SEX = (
    ("M", "MASCULINO"),
    ("F", "FEMININO"),
)


class Actor(models.Model):
    name = models.CharField(max_length=200)
    birth_date = models.DateField(null=True, blank=True)
    nationality = models.CharField(
        max_length=100, choices=NATIONALITY_CHOICES, blank=True, null=True
    )
    sex = models.CharField(max_length=30, choices=SEX, null=True, blank=True)

    def __str__(self):
        return self.name
