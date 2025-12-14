import random
from datetime import date

from django.core.management.base import BaseCommand
from core.models import (
    Author, Book,
    Student, Course, Enrollment
)

class Command(BaseCommand):
    help = "Seed database with sample data (max 10 entries)"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS(" Seeding database..."))

        self.create_authors()
        self.create_books()
        self.create_students()
        self.create_courses()
        self.create_enrollments()

        self.stdout.write(self.style.SUCCESS("✅ Seeding completed"))

    # -----------------------------
    # Authors
    # -----------------------------
    def create_authors(self):
        for i in range(1, 6):
            Author.objects.get_or_create(
                email=f"author{i}@example.com",
                defaults={
                    "name": f"Author {i}",
                    "bio": f"Bio of Author {i}"
                }
            )
        self.stdout.write("✔ Authors created")

    # -----------------------------
    # Books
    # -----------------------------
    def create_books(self):
        authors = list(Author.objects.all())

        for i in range(1, 11):
            Book.objects.get_or_create(
                title=f"Book {i}",
                defaults={
                    "author": random.choice(authors),
                    "published_date": date(2020, 1, i),
                    "price": random.randint(100, 500),
                    "in_stock": True
                }
            )
        self.stdout.write("✔ Books created")

    # -----------------------------
    # Students
    # -----------------------------
    def create_students(self):
        for i in range(1, 11):
            Student.objects.get_or_create(
                student_id=f"STD{i}",
                defaults={
                    "name": f"Student {i}",
                    "email": f"student{i}@example.com"
                }
            )
        self.stdout.write("✔ Students created")

    # -----------------------------
    # Courses
    # -----------------------------
    def create_courses(self):
        for i in range(1, 6):
            Course.objects.get_or_create(
                code=f"CSE{i}",
                defaults={
                    "title": f"Course {i}"
                }
            )
        self.stdout.write("✔ Courses created")

    # -----------------------------
    # Enrollments (Many-to-Many)
    # -----------------------------
    def create_enrollments(self):
        students = list(Student.objects.all())
        courses = list(Course.objects.all())

        for student in students[:10]:
            course = random.choice(courses)

            Enrollment.objects.get_or_create(
                student=student,
                course=course,
                defaults={
                    "grade": random.choice(["A", "B", "C", ""])
                }
            )
        self.stdout.write("✔ Enrollments created")
