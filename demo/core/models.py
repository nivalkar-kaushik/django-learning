from django.db import models
# from django.contrib.auth.models import User

# # One-to-One Relationship
# class UserProfile(models.Model):
#     user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
#     bio = models.TextField(blank=True)
#     phone = models.CharField(max_length=15, blank=True)
#     birth_date = models.DateField(null=True, blank=True)

#     def __str__(self):
#         return f"{self.user.username}'s Profile"

# Many-to-One (ForeignKey) Relationship
class Author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')
    published_date = models.DateField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    in_stock = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.title} by {self.author.name}"

# Many-to-Many Relationship
class Student(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    
    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=10, unique=True)
    students = models.ManyToManyField(Student, through='Enrollment', related_name='courses')
    
    def __str__(self):
        return f"{self.code}: {self.title}"

class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField(auto_now_add=True)
    grade = models.CharField(max_length=2, blank=True, null=True)
    
    class Meta:
        unique_together = ('student', 'course')
    
    def __str__(self):
        return f"{self.student.name} in {self.course.title}"

# Self-Referential Relationship
# class Employee(models.Model):
#     name = models.CharField(max_length=100)
#     position = models.CharField(max_length=100)
#     manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subordinates')
#     hire_date = models.DateField()
    
#     def __str__(self):
#         return f"{self.name} - {self.position}"

# # One-to-One with Inheritance (Proxy Model)
# class PremiumUser(User):
#     class Meta:
#         proxy = True
#         ordering = ['-date_joined']
    
#     def get_discount(self):
#         return 0.2  # 20% discount for premium users

# # Multi-table Inheritance
# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     description = models.TextField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     created_at = models.DateTimeField(auto_now_add=True)
    
#     class Meta:
#         abstract = True

# class BookProduct(Product):
#     author = models.CharField(max_length=100)
#     isbn = models.CharField(max_length=13, unique=True)
#     pages = models.PositiveIntegerField()

# class DigitalProduct(Product):
#     download_link = models.URLField()
#     file_size = models.PositiveIntegerField(help_text="File size in KB")
#     compatible_with = models.CharField(max_length=200)

# # Through Model for Custom M2M
# class Store(models.Model):
#     name = models.CharField(max_length=100)
#     location = models.CharField(max_length=200)
#     products = models.ManyToManyField(Product, through='Inventory')

# class Inventory(models.Model):
#     store = models.ForeignKey(Store, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField(default=0)
#     last_restocked = models.DateTimeField(auto_now=True)
    
#     class Meta:
#         verbose_name_plural = "inventory"
#         unique_together = ('store', 'product')