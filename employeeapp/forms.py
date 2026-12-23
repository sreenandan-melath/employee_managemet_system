from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):
    class Meta:    #configuration information for the model form
        model=Employee  #this model form is associated with the Employee model
        fields=[
            'name',
            'email',
            'phone',
            'department',
            'salary',
            'joining_date',
            'photo'               # or we can use '__all__' to include all fields of the model in the form
        ]
        widgets={
            'joining_date':forms.DateInput(attrs={'type':'date'})
        }
