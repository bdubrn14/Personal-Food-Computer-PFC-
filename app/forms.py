from django import forms

class DateTimeForm(forms.Form):
    start_time = forms.DateTimeField(
        required=False,
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local", "placeholder": "Optional"},
        ),
        input_formats=["%Y-%m-%dT%H:%M"],
    )
