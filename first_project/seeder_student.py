import os
from pydoc_data.topics import topics

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'first_project.settings')
import django
django.setup()

import random
from first_app.models import Student
from faker import Faker
fakegen = Faker()
students = ['tai', 'nhu', 'vinh', 'nghia']
Student = ['Seatch']
def add_student():
    t=Student.objects.get_or_create(name=random.choice(students))[0]
    t.save()
    return t;
def seeder(n=5):
    for i in range(n):
        name=add_student()

if __name__ == '__main__':
    print('seeder')
    seeder(10)
    print('seeder success')