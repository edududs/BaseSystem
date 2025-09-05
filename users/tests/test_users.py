import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient
from users.tests.factories import UserFactory

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    return UserFactory()


@pytest.fixture
def authenticated_client(api_client, user):
    url = reverse("token_obtain_pair")
    response = api_client.post(
        url, {"username": user.username, "password": "password123"}
    )
    token = response.data["access"]
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
    return api_client


@pytest.mark.django_db
def test_token_obtain(api_client, user):
    url = reverse("token_obtain_pair")
    data = {"username": user.username, "password": "password123"}
    response = api_client.post(url, data)

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_token_refresh(api_client, user):
    obtain_url = reverse("token_obtain_pair")
    refresh_url = reverse("token_refresh")

    obtain_response = api_client.post(
        obtain_url, {"username": user.username, "password": "password123"}
    )
    refresh = obtain_response.data["refresh"]

    response = api_client.post(refresh_url, {"refresh": refresh})

    assert response.status_code == 200
    assert "access" in response.data


@pytest.mark.django_db
def test_user_list_requires_authentication(api_client):
    url = reverse("user-list")
    response = api_client.get(url)

    assert response.status_code == 401  # Não autenticado deve retornar 401


@pytest.mark.django_db
def test_user_list_authenticated(authenticated_client):
    url = reverse("user-list")
    response = authenticated_client.get(url)

    assert response.status_code == 200
    assert len(response.data) >= 1


@pytest.mark.django_db
def test_user_detail(authenticated_client, user):
    url = reverse("user-detail", kwargs={"pk": user.pk})

    response = authenticated_client.get(url)

    assert response.status_code == 200
    assert response.data["username"] == user.username


@pytest.mark.django_db
def test_create_user():
    user_test = User.objects.create_user("Eduardo", "dudulj@live.com", "Senha123")

    assert user_test.username == "Eduardo"
    assert user_test.email == "dudulj@live.com"
    assert user_test.check_password("Senha123") is True
    assert user_test.is_active is True
    assert user_test.is_staff is False
    assert user_test.is_superuser is False


@pytest.mark.django_db
def test_delete_user(authenticated_client, user):
    url = reverse("user-detail", kwargs={"pk": user.pk})

    delete_response = authenticated_client.delete(url)
    assert delete_response.status_code in [200, 204]

    get_response = authenticated_client.get(url)
    assert get_response.status_code in [404, 401]
