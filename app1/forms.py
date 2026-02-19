from django import forms
from .models import employee, holidays, news

class employeeform(forms.ModelForm):
    class Meta:
        model = employee
        fields = "__all__"

class holidayform(forms.ModelForm):
    class Meta:
        model = holidays
        fields = "__all__"

class newsform(forms.ModelForm):
    class Meta:
        model = news
        fields = "__all__"
