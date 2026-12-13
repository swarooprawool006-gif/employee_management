from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee
        fields = '__all__'

    def clean_salary(self):
        salary = self.cleaned_data['salary']
        if salary <= 0:
            raise forms.ValidationError("Salary must be greater than 0.")
        return salary

    def clean_experience(self):
        experience = self.cleaned_data['experience']
        if experience > 50:
            raise forms.ValidationError("Experience cannot exceed 50 years.")
        return experience