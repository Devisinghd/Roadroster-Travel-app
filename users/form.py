from django import forms
from django.contrib.auth import get_user_model
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
import phonenumbers

User = get_user_model()

class IdentifierForm(forms.Form):
    identifier = forms.CharField(label="Phone number or email",max_length=255)

    def clean_identifier(self):
        value = self.cleaned_data['identifier'].strip()
        if "@" in value:
            validate_email(value)
            return value.lower()

        try:
            number = phonenumbers.parse(value, "IN")
        except phonenumbers.NumberParseException:
            raise ValidationError("Enter a valid phone or email.")
        if not phonenumbers.is_valid_number(number):
            raise ValidationError("Enter a valid phone or email.")
        return phonenumbers.format_number(number, phonenumbers.PhoneNumberFormat.E164)

class OTPForm(forms.Form):
    code = forms.CharField(min_length=6, max_length=6)

class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name']


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.required = True