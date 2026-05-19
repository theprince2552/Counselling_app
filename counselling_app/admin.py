from django.contrib import admin

# Register your models here.
from .models import Enrollment, Payment

admin.site.register(Enrollment)
admin.site.register(Payment)

# Register your models here.
