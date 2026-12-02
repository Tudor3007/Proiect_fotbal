from django.db import models
from django.contrib.postgres.fields import ArrayField
from django.urls import reverse
from django.contrib.auth.models import AbstractUser

class Utilizator(AbstractUser):
    telefon = models.CharField(max_length=15, null=True, blank=True)
    data_nasterii = models.DateField(null=True, blank=True)
    oras = models.CharField(max_length=50, null=True, blank=True)
    tara = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        verbose_name = "Utilizator"
        verbose_name_plural = "Utilizatori"

    def __str__(self):
        return self.username

class Profil(models.Model):
    utilizator = models.OneToOneField(Utilizator, on_delete=models.CASCADE, related_name="profil")
    echipa_favorita = models.CharField(max_length=50, null=True, blank=True)
    poza_profil = models.ImageField(upload_to="profiluri/", null=True, blank=True)
    strada = models.CharField(max_length=100, null=True, blank=True)
    marime_preferata = models.CharField(max_length=10, null=True, blank=True)
    cod_postal = models.CharField(max_length=6, null=True, blank=True)

    class Meta:
        verbose_name='Profil'
        verbose_name_plural='Profiluri'

    def __str__(self):
        return f"Profil {self.utilizator.username}"


class Departament(models.Model):
    nume = models.CharField(max_length=50, unique=True)
    descriere = models.TextField(null=True, blank=True)
    sef = models.OneToOneField("Angajat", on_delete=models.SET_NULL, null=True, blank=True,
                               related_name="departament_condus")

    class Meta:
        verbose_name='Departament'
        verbose_name_plural='Departamente'

    def __str__(self):
        return self.nume


class Angajat(models.Model):
    utilizator = models.OneToOneField(Utilizator, on_delete=models.CASCADE, related_name="angajat")
    departament = models.ForeignKey(Departament, on_delete=models.PROTECT, related_name="angajati")
    functie = models.CharField(max_length=50)
    salariu = models.DecimalField(max_digits=10, decimal_places=2)
    data_angajare = models.DateField()

    class Meta:
        verbose_name='Angajat'
        verbose_name_plural='Angajati'

    def __str__(self):
        return f"{self.utilizator.username} - {self.functie}"








class Brand(models.Model):
    nume = models.CharField(
        max_length=50,
        unique=True,
        help_text="Numele brandului (ex: Nike, Adidas)",
        error_messages={"unique": "Exista deja un brand cu acest nume."},
    )
    tara_origine = models.CharField(max_length=50, null=True, blank=True)
    an_infiintare = models.PositiveIntegerField(null=True, blank=True)
    website = models.URLField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "Branduri"
        ordering = ["nume"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_infiintare__gte=1800) & models.Q(an_infiintare__lte=2026),
                name="brand_an_valid",
                violation_error_message="Anul trebuie sa fie intre 1800 si 2026.",
            ),
        ]

    def __str__(self):
        return self.nume


class Categorie(models.Model):
    nume = models.CharField(
        max_length=50,
        unique=True,
        help_text="Numele categoriei (ex: Ghete, Tricouri)",
        error_messages={"unique": "Exista deja o categorie cu acest nume"}
    )
    slug = models.SlugField(
        max_length=50,
        unique=True,
    )
    descriere = models.TextField(null=True, blank=True)
    culoare = models.CharField(
        max_length=7,
        default="#000000",
        help_text="Culoarea categoriei (ex: #FF0000)"
    )
    sigla = models.ImageField(
        upload_to="categorii/",
        null=True,
        blank=True,
    )
    ordine_afisare = models.PositiveIntegerField(default=0)


    class Meta:
        verbose_name_plural = "Categorii"
        ordering = ["ordine_afisare"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ordine_afisare__gte=0),
                name="categorii_ordine_afisare",
                violation_error_message="Numarul trebuie sa fie mai mare sau egal cu 0"
            ),
        ]

    def __str__(self):
        return self.nume

    def get_absolute_url(self):
        return reverse("categorie", args=[self.slug])


class Magazin(models.Model):
    nume = models.CharField(
        max_length=100,
        help_text="Numele magazinului (ex: Goal Gear Centru)",
        error_messages={"max_length": "Lungimea maxima a textului este depasita"},
    )
    adresa = models.CharField(
        max_length=200,
        help_text="Adresa magazinului",
    )
    oras = models.CharField(
        max_length=50,
        help_text="Oras",
    )
    telefon = models.CharField(
        max_length=15,
        error_messages={"max_length": "Numarul de telefon este prea lung"}
    )
    data_deschidere = models.DateField(
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name_plural = "Magazine"
        ordering = ["oras", "nume"]

    def __str__(self):
        return f"{self.nume} ({self.oras})"


class Produs(models.Model):

    class Gen(models.TextChoices):
        BARBATI = "barbati", "Barbati"
        FEMEI = "femei", "Femei"
        COPII = "copii", "Copii"
        UNISEX = "unisex", "Unisex"

    nume = models.CharField(
        max_length=50,
        help_text="Numele produsului"
    )
    descriere = models.TextField(null=True, blank=True)
    pret = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        help_text="Pretul produsului",
        error_messages={"max_digits" : "Pretul depaseste lungimea permisa"}
    )
    culoare = models.CharField(
        max_length=50,
        null=True,
        blank=True,
    )
    marimi_disponibile = ArrayField(
        models.CharField(max_length=5),
        default=list,
        blank=True,
        help_text="Marimi disponibile prin virgula (40,41,42)",
    )
    gen = models.CharField(
        max_length=10,
        choices=Gen.choices,
        default=Gen.UNISEX,
    )
    in_promotie = models.BooleanField(default=False)
    data_adaugare = models.DateTimeField(auto_now_add=True)
    imagine = models.ImageField(upload_to="produse/",null=True, blank=True)
    stoc= models.PositiveIntegerField(default=0, help_text="Numarul Produselor in Stoc")
    taguri = ArrayField(
        models.CharField(max_length=30),
        default=list,
        blank=True,
        help_text="Tagul asociat produselor",
    )
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True)
    magazine = models.ManyToManyField(Magazin, through="DisponibilIn", blank=True)

    class Meta:
        verbose_name_plural = "Produse"
        ordering = ["nume"]
        indexes = [
            models.Index(fields=["nume"], name="produs_nume_idx"),
            models.Index(fields=["gen"], name="produs_gen_idx"),
            models.Index(fields=["in_promotie"], name="produs_in_promotie_idx"),
            models.Index(fields=["pret"], name="produs_pret_idx"),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="produs_pret_valid",
                violation_error_message="Pretul trebuie sa fie mai mare ca 0",

            )
        ]

    def __str__(self):
        return self.nume

    def get_absolute_url(self):
        return reverse("produs", args=[self.id])

class Raion(models.Model):
    magazin= models.ForeignKey(Magazin, on_delete=models.CASCADE)
    numar = models.PositiveIntegerField(help_text="Numarul Raionului")
    nume= models.CharField(max_length=50, help_text="Numele Raionului (ex: Ghete, Tricouri)")
    etaj = models.IntegerField(default=0, help_text="Numarul etajului")

    class Meta:
        verbose_name_plural = "Raioane"
        ordering = ["magazin", "numar"]
        constraints = [
            models.UniqueConstraint(
                fields=["magazin", "numar"],
                name = "raion_numar_unic_in_magazin",
                violation_error_message="exista deja un raion cu acest numar in magazin",
            ),
            models.CheckConstraint(
                condition=models.Q(etaj__gte=0) & models.Q(etaj__lte=5),
                name="raion_etaj_valid",
                violation_error_message="Etajul este invalid"
            )
        ]

    def __str__(self):
        return f"Raion {self.numar} - {self.nume} ({self.magazin.nume})"

class DisponibilIn(models.Model):
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    magazin = models.ForeignKey(Magazin, on_delete=models.CASCADE)
    cantitate = models.PositiveIntegerField(default=0, help_text="Bucati disponibile in stoc")

    class Meta:
        verbose_name_plural = "Disponibilitate in magazine"
        verbose_name= "Disponibilitate"
        constraints = [
            models.UniqueConstraint(
                fields=["produs", "magazin"],
                name="disponibil_in_produs_magazin",
                violation_error_message="combinatia apare deja",
            ),
            models.CheckConstraint(
                condition=models.Q(cantitate__gte=0),
                name="disponibil_in_cantitate_valida",
                violation_error_message="Cantitatea selectata este invalida",
            )
        ]
    def __str__(self):
        return f"{self.produs.nume} x{self.cantitate} - disponibil in {self.magazin.nume}"


class Voucher(models.Model):
    cod = models.CharField(max_length=50, unique=True)
    procent_reducere = models.PositiveSmallIntegerField(help_text="Reducerea in procente (1-99)")
    data_expirare = models.DateField(help_text="Data expirare")

    class Meta:
        verbose_name='Voucher'
        verbose_name_plural='Vouchere'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=1, procent_reducere__lt=100),
                name="voucher_procent_valid",
                violation_error_message="procentul introdus este invalid",
            )
        ]

    def __str__(self):
        return f"{self.cod} - (-{self.procent_reducere}%)"


class Comanda(models.Model):
    class Status(models.TextChoices):
        PLASATA = "plasata", "Plasata"
        IN_PROCESARE = "in_procesare", "In procesare"
        EXPEDIATA = "expediata", "Expediata"
        LIVRATA = "livrata", "Livrata"
        ANULATA = "anulata", "Anulata"

    utilizator = models.ForeignKey(Utilizator, on_delete=models.SET_NULL, null=True, blank=True, related_name="comenzi")
    voucher = models.ForeignKey(Voucher, on_delete=models.SET_NULL, null=True, blank=True, related_name="comenzi")
    produse = models.ManyToManyField(Produs, through= "ComandaProdus", related_name="comenzi")
    adresa_livrare = models.CharField(max_length=200)
    data_comanda = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLASATA)
    livrare_curier = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Comanda"
        verbose_name_plural = "Comenzi"
        ordering = ["-data_comanda"]

    def __str__(self):
        return f"Comanda #{self.id} - {self.utilizator}"


class ComandaProdus(models.Model):
    comanda = models.ForeignKey(Comanda, on_delete=models.CASCADE)
    produs = models.ForeignKey(Produs, on_delete=models.PROTECT)
    cantitate = models.PositiveIntegerField(default=1)

    class Meta:
        verbose_name='Comanda produs'
        verbose_name_plural='Produse comandate'
        constraints = [
            models.UniqueConstraint(
                fields=["comanda", "produs"],
                name="comanda_produs_unic",
                violation_error_message="nu ai voie sa comanzi acelasi produs de 2 ori"
            ),
            models.CheckConstraint(
                condition=models.Q(cantitate__gte=1),
                name="comanda_cantitate_valida",
                violation_error_message="Cantitatea selectata este invalida",
            )
        ]

    def __str__(self):
        return f"{self.produs.nume} x{self.cantitate} (comanda#{self.comanda.id})"

class Review(models.Model):
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name="reviewuri")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="reviewuri")
    rating = models.PositiveSmallIntegerField(help_text="Nota de la 1 la 5")
    comentariu = models.TextField(null=True, blank=True)
    data_review = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name='Review'
        verbose_name_plural='Reviewuri'
        ordering = ["-data_review"]
        constraints = [
            models.UniqueConstraint(
                fields=["utilizator", "produs"],
                name="utilizator_produs_unic",
                violation_error_message="Nu puteti da mai mult de un review aceluiasi produs"
            ),
            models.CheckConstraint(
                condition=models.Q(rating__gte=1, rating__lte=5),
                name="review_rating_valid",
                violation_error_message="Ratingul selectat este invalid",
            )
        ]

    def __str__(self):
        return f"{self.produs.nume} - {self.rating}/5 ({self.utilizator})"



class Favorite(models.Model):
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name="favorite")
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE, related_name="favorite")
    data_adaugare = models.DateTimeField(auto_now_add=True)
    notificare_reducere = models.BooleanField(default=True)

    class Meta:
        verbose_name='Favorite'
        verbose_name_plural='Favorite'
        ordering = ["-data_adaugare"]
        constraints = [
            models.UniqueConstraint(
                fields=["utilizator", "produs"],
                name="utilizator_produs_favorit_unic",
                violation_error_message="Nu puteti adauga acelasi produs de mai multe ori la favorite"
            ),
        ]

    def __str__(self):
        return f"{self.utilizator} - {self.produs.nume}"




