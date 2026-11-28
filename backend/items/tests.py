import pytest
from datetime import date
from django.core.management import call_command
from django.urls import reverse
from rest_framework.test import APIClient
from items.models import Record


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def sample_records(db):
    Record.objects.create(date=date(2025, 5, 1), name="Альфа", quantity=10, distance=100.5)
    Record.objects.create(date=date(2025, 5, 2), name="Бета", quantity=50, distance=250.0)
    Record.objects.create(date=date(2025, 5, 3), name="Гамма", quantity=30, distance=50.0)


@pytest.mark.django_db
def test_get_records_list(api_client, sample_records):
    url = reverse('record-list')
    response = api_client.get(url)
    assert response.status_code == 200
    assert response.data['count'] == 3


@pytest.mark.django_db
def test_filter_operations(api_client, sample_records):
    url = reverse('record-list')
    res1 = api_client.get(url, {'column': 'name', 'condition': 'contains', 'value': 'бет'})
    assert res1.status_code == 200
    assert res1.data['count'] == 1
    assert res1.data['results'][0]['name'] == 'Бета'

    res2 = api_client.get(url, {'column': 'quantity', 'condition': 'equals', 'value': '50'})
    assert res2.status_code == 200
    assert res2.data['count'] == 1

    res3 = api_client.get(url, {'column': 'quantity', 'condition': 'gt', 'value': '20'})
    assert res3.data['count'] == 2
    res4 = api_client.get(url, {'column': 'distance', 'condition': 'lt', 'value': '150.0'})
    assert res4.data['count'] == 2

    res5 = api_client.get(url, {'column': 'date', 'condition': 'equals', 'value': '2025-05-01'})
    assert res5.data['count'] == 1


@pytest.mark.django_db
def test_filter_validation_errors(api_client, sample_records):
    url = reverse('record-list')
    assert api_client.get(url, {'column': 'invalid', 'condition': 'equals', 'value': '1'}).status_code == 400
    assert api_client.get(url, {'column': 'name', 'condition': 'invalid', 'value': '1'}).status_code == 400
    assert api_client.get(url, {'column': 'quantity', 'condition': 'contains', 'value': '1'}).status_code == 400
    assert api_client.get(url, {'column': 'name', 'condition': 'gt', 'value': 'a'}).status_code == 400
    assert api_client.get(url, {'column': 'name', 'condition': 'lt', 'value': 'a'}).status_code == 400
    assert api_client.get(url, {'column': 'quantity', 'condition': 'gt', 'value': 'abc'}).status_code == 400


@pytest.mark.django_db
def test_sorting_valid_and_invalid(api_client, sample_records):
    url = reverse('record-list')
    res_valid = api_client.get(url, {'sort_by': 'quantity', 'order': 'desc'})
    assert res_valid.status_code == 200
    assert res_valid.data['results'][0]['quantity'] == 50

    res_invalid = api_client.get(url, {'sort_by': 'date', 'order': 'asc'})
    assert res_invalid.status_code == 400


@pytest.mark.django_db
def test_seed_db_command():
    assert Record.objects.count() == 0
    call_command('seed_db')
    assert Record.objects.count() == 55
    call_command('seed_db')
    assert Record.objects.count() == 55
