from django.db import models


class Address(models.Model):
    street = models.CharField("Rua", max_length=255, blank=True, null=True)
    number = models.CharField("Número", max_length=10, blank=True, null=True)
    complement = models.CharField("Complemento", max_length=255, blank=True, null=True)
    district = models.CharField("Bairro", max_length=255, blank=True, null=True)
    city = models.CharField("Cidade", max_length=255, blank=True, null=True)
    state = models.CharField("Estado", max_length=2, blank=True, null=True)
    zip_code = models.CharField("CEP", max_length=9, blank=True, null=True)

    def __str__(self):
        return (
            f"{self.street}, {self.number} - {self.district}, {self.city}/{self.state}"
        )
