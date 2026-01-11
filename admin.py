from django.contrib import admin
from .models import Prediction


from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('user', 'fever', 'cough', 'headache', 'result', 'created_at')
