from django.db import models
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.hashers import check_password as django_check_password


class Users(AbstractUser):
    # Remove username, email, first_name, last_name, is_active, password, last_login
    # as they're provided by AbstractUser
    
    #personal informations
    middle_name = models.CharField(max_length=30, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    sex = models.CharField(max_length=10, choices=[
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
        ('OTHER', 'Other'),
    ])

    #guardian informations
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    guardian_name = models.CharField(max_length=150, blank=True, null=True)
    guardian_contact = models.CharField(max_length=15, blank=True, null=True)
    emergency_contact = models.CharField(max_length=15, blank=True, null=True)
    father_name = models.CharField(max_length=150, blank=True, null=True)
    mother_name = models.CharField(max_length=150, blank=True, null=True)
    grandfather_name = models.CharField(max_length=150, blank=True, null=True)
    grandmother_name = models.CharField(max_length=150, blank=True, null=True)
    father_number = models.CharField(max_length=15, blank=True, null=True)
    mother_number = models.CharField(max_length=15, blank=True, null=True)

    #address informations
    country = models.CharField(max_length=100, blank=True, null=True)
    #permanent address
    permanent_state = models.CharField(max_length=100, blank=True, null=True)
    permanent_city = models.CharField(max_length=100, blank=True, null=True)
    permanent_local_government = models.CharField(max_length=100, blank=True, null=True)
    permanent_ward_number = models.CharField(max_length=10, blank=True, null=True)
    permanent_tole = models.CharField(max_length=255, blank=True, null=True)
    permanent_postal_code = models.CharField(max_length=20, blank=True, null=True)

    #temporary address
    temp_state = models.CharField(max_length=100, blank=True, null=True)
    temp_city = models.CharField(max_length=100, blank=True, null=True)
    temp_local_government = models.CharField(max_length=100, blank=True, null=True)
    temp_ward_number = models.CharField(max_length=10, blank=True, null=True)
    temp_tole = models.CharField(max_length=255, blank=True, null=True)
    temp_postal_code = models.CharField(max_length=20, blank=True, null=True)


    #account informations
    # is_active, password, last_login are provided by AbstractUser
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    role = models.CharField(max_length=20, choices=[
        ('ADMIN', 'Admin'),
        ('ENGINEER', 'Engineer'),
        ('GUEST', 'Guest'),
        ('STUDENT', 'Student'),
        ('TEACHER', 'Teacher'),
        ('GUARDIAN', 'Guardian'),
        ('STAFF', 'Staff'),
    ])
    status = models.CharField(max_length=20, choices=[
        ('Graduated', 'Graduated'),
        ('Enrolled', 'Enrolled'),
        ('Left', 'Left'),
    ], default='Enrolled')
    left_date = models.DateField(blank=True, null=True)
    graduated_date = models.DateField(blank=True, null=True)
    left_reason = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.username
    
    # check_password is provided by AbstractUser, no need to override

    class Meta:
        db_table = 'tbl_users'
