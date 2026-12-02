import pytest
from django.urls import reverse
from rest_framework import status

from students.models import Course


@pytest.mark.django_db
def test_retrieve_course(client, course_factory, student_factory):
    student = student_factory()
    course = course_factory(students=[student])
    response = client.get(reverse('courses-detail', args=[course.pk]))
    assert response.status_code == status.HTTP_200_OK
    assert response.data['id'] == course.pk
    assert response.data['name'] == course.name
    assert response.data['students'] == [student.pk]


@pytest.mark.django_db
def test_list_courses(client, course_factory):
    courses = course_factory(_quantity=5)
    response = client.get(reverse('courses-list'))
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == len(courses)
    assert {item['id'] for item in response.data} == {
        course.pk for course in courses
    }


@pytest.mark.django_db
def test_filter_courses_by_id(client, course_factory):
    courses = course_factory(_quantity=5)
    response = client.get(reverse('courses-list'), data={'id': courses[0].pk})
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['id'] == courses[0].pk


@pytest.mark.django_db
def test_filter_courses_by_name(client, course_factory):
    course = course_factory(name='Python')
    course_factory(name='Java')
    response = client.get(reverse('courses-list'), data={'name': course.name})
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) == 1
    assert response.data[0]['id'] == course.pk
    assert response.data[0]['name'] == course.name


@pytest.mark.django_db
def test_create_course(client):
    data = {'name': 'Python Developer', 'students': []}
    response = client.post(reverse('courses-list'), data=data, format='json')
    assert response.status_code == status.HTTP_201_CREATED
    assert response.data['name'] == data['name']
    assert Course.objects.count() == 1
    assert Course.objects.filter(pk=response.data['id'], name=data['name']).exists()


@pytest.mark.django_db
def test_update_course(client, course_factory):
    course = course_factory()
    data = {'name': 'Updated Python Course'}
    response = client.patch(
        reverse('courses-detail', args=[course.pk]), data=data, format='json'
    )
    assert response.status_code == status.HTTP_200_OK
    course.refresh_from_db()
    assert course.name == data['name']
    assert response.data['name'] == data['name']


@pytest.mark.django_db
def test_delete_course(client, course_factory):
    course = course_factory()
    course_id = course.pk
    response = client.delete(reverse('courses-detail', args=[course_id]))
    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert not Course.objects.filter(pk=course_id).exists()
