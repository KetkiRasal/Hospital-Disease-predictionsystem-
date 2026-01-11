from django import forms

class PredictionForm(forms.Form):
    fever = forms.IntegerField()
    cough = forms.IntegerField()
    headache = forms.IntegerField()
