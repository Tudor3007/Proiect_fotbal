from django.urls import path
from . import views
from django.urls import path, re_path

urlpatterns = [
    path("",views.index, name="index"),
    path("info", views.info, name="info"),
    path("log", views.log, name="log"),
    path("istoric", views.istoric, name="istoric"),
    path("despre", views.despre, name="despre"),
    re_path(r"^accesare(?P<id>\d+)$", views.accesare, name="accesare"),
    path("produse", views.produse, name="produse"),
    path("contact", views.contact, name="contact"),
    path("cos_virtual", views.cos_virtual, name="cos_virtual"),
    path("trimite_mail", views.trimite_mail, name="trimite_mail"),
    path("produse/<int:id>", views.produs, name="produs"),
    path("categorii/<slug:slug>", views.categorie, name="categorie"),
    path("inregistrare", views.inregistrare, name="inregistrare"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("profil", views.profil, name="profil"),
    path("schimba_parola", views.schimba_parola, name="schimba_parola"),
    path("editeaza_date", views.editeaza_date, name="editeaza_date"),

]