from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from datetime import date
from .models import Utilizator, Profil



class InregistrareForm(UserCreationForm):
    echipa_favorita = forms.CharField(max_length=50, required=False)
    strada = forms.CharField(max_length=100, required=False)
    marime_preferata = forms.CharField(max_length=10, required=False)
    cod_postal = forms.CharField(max_length=6, required=False)
    poza_profil = forms.ImageField(required=False)

    class Meta:
        model = Utilizator
        fields = ("username", "first_name", "last_name", "email", "telefon", "data_nasterii", "oras", "tara")
        widgets = {
            "data_nasterii": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__ (self, *args, **kwargs):
        super(). __init__(*args, **kwargs)
        for camp in ["first_name", "last_name", "email", "telefon", "data_nasterii", "oras", "tara"]:
            self.fields[camp].required = True

    def clean_telefon(self):
        telefon = self.cleaned_data["telefon"]
        if telefon.isdigit() == 0 or len(telefon) != 10 or telefon.startswith("07") == 0:
            raise forms.ValidationError("Telefon invalid")
        return telefon

    def clean_data_nasterii(self):
        data_n = self.cleaned_data["data_nasterii"]
        azi = date.today()
        varsta = azi.year - data_n.year - ((azi.month, azi.day) < (data_n.month, data_n.day))
        if varsta < 16:
            raise forms.ValidationError("Trebuie sa ai minim 16 ani")
        return data_n

    def clean_oras(self):
        oras = self.cleaned_data["oras"]
        if oras.replace(" ","").replace("-","").isalpha() == 0:
            raise forms.ValidationError("Oras invalid (trebuie sa contina doar litere")
        return oras

    def clean_cod_postal(self):
        cod = self.cleaned_data["cod_postal"]
        if cod and (cod.isdigit() == 0 or len(cod) != 6):
            raise forms.ValidationError("Cod postal invalid (trebuie sa contina doar 6 CIFRE")
        return cod

    def save(self):
        utilizator = super().save()
        date_profil = {
            "echipa_favorita": self.cleaned_data["echipa_favorita"],
            "strada": self.cleaned_data["strada"],
            "marime_preferata": self.cleaned_data["marime_preferata"],
            "cod_postal": self.cleaned_data["cod_postal"],
            "poza_profil": self.cleaned_data["poza_profil"],
        }
        if any(date_profil.values()):
            Profil.objects.create(utilizator=utilizator, **date_profil)
        return utilizator


class LoginForm(AuthenticationForm):
    ramane_logat = forms.BooleanField(required=False, label="Pastreaza-ma logat o zi" )


class EditareForm(forms.ModelForm):
    echipa_favorita = forms.CharField(max_length=50, required=False)
    strada = forms.CharField(max_length=100, required=False)
    marime_preferata = forms.CharField(max_length=10, required=False)
    cod_postal = forms.CharField(max_length=6, required=False)
    poza_profil = forms.ImageField(required=False)

    class Meta:
        model = Utilizator
        fields=("first_name", "last_name", "email", "telefon", "data_nasterii", "oras", "tara")
        widgets = {
            "data_nasterii": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for camp in ["first_name", "last_name", "email", "telefon", "data_nasterii", "oras", "tara"]:
            self.fields[camp].required = True

    clean_telefon = InregistrareForm.clean_telefon
    clean_data_nasterii = InregistrareForm.clean_data_nasterii
    clean_oras = InregistrareForm.clean_oras
    clean_cod_postal = InregistrareForm.clean_cod_postal

    def save(self):
        utilizator = super().save()
        date_profil = {
            "echipa_favorita": self.cleaned_data["echipa_favorita"],
            "strada": self.cleaned_data["strada"],
            "marime_preferata": self.cleaned_data["marime_preferata"],
            "cod_postal": self.cleaned_data["cod_postal"],
        }
        if self.cleaned_data["poza_profil"]:
            date_profil["poza_profil"] = self.cleaned_data["poza_profil"]
        are_profil = Profil.objects.filter(utilizator=utilizator).exists()
        if are_profil or any(date_profil.values()):
            Profil.objects.update_or_create(utilizator=utilizator, defaults=date_profil)
        return utilizator


