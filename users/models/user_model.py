from django.contrib.auth.models import AbstractUser
from django.db import models

from .address import Address


class User(AbstractUser):
    cpf = models.CharField("CPF", max_length=14, unique=True)
    phone = models.CharField("Telefone", max_length=15, blank=True, null=True)
    birth_date = models.DateField("Data de Nascimento", blank=True, null=True)
    adress = models.ForeignKey(
        Address,
        verbose_name="Endereço",
        on_delete=models.SET_NULL,
        related_name="users",
        blank=True,
        null=True,
    )

    def __str__(self):
        return f"{self.get_full_name() or self.username}"
