import factory
from django.contrib.auth import get_user_model
from faker import Faker

User = get_user_model()
fake = Faker("pt_BR")


class UserFactory(factory.django.DjangoModelFactory):
    username = factory.Sequence(lambda n: f"user_{n}")
    email = factory.LazyAttribute(lambda x: f"{x.username}@example.com")
    first_name = factory.LazyAttribute(lambda _: fake.first_name())
    last_name = factory.LazyAttribute(lambda _: fake.last_name())
    cpf = factory.LazyAttribute(lambda _: fake.cpf())
    phone = factory.LazyAttribute(lambda _: fake.phone_number())
    birth_date = factory.LazyAttribute(lambda _: fake.date_of_birth())
    is_staff = False
    is_superuser = False

    class Meta:
        model = User
        skip_postgeneration_save = True

    @factory.post_generation
    def password(self, create, extracted, **kwargs):
        password = extracted or "password123"
        self.set_password(password)
        if create:
            self.save()
