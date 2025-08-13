# gestion_produits_stock/admin.py

from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum, F
from django.db.models.functions import Coalesce

from .models import (
    Client, Categorie, Fournisseur, LieuStockage, Produit,
    Stock, StockMovement, Facture, LigneFacture, Paiement
)


# =====================================================================
# Configuration personnalisée pour le modèle Client
# =====================================================================
@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('nom', 'email', 'telephone', 'actions_banque_caisse')
    search_fields = ('nom', 'email', 'telephone')

    def actions_banque_caisse(self, obj):
        """ Crée un lien pour accéder à la page Banque & Caisse """
        return format_html(
            '<a class="button" href="{}">Banque & Caisse</a>',
            f'/clients/banque-caisse/{obj.pk}/'
        )
    actions_banque_caisse.short_description = 'Actions'
    actions_banque_caisse.allow_tags = True


# =====================================================================
# Configuration personnalisée pour le modèle Produit
# =====================================================================
@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ('nom', 'code_produit', 'prix_unitaire', 'get_stock_total', 'categorie', 'fournisseur')
    search_fields = ('nom', 'code_produit')
    list_filter = ('categorie', 'fournisseur')

    def get_stock_total(self, obj):
        total_stock = Stock.objects.filter(produit=obj).aggregate(
            total=Coalesce(Sum('quantite'), 0, output_field=F('quantite').field)
        )['total']
        return total_stock if total_stock is not None else 0
    get_stock_total.short_description = 'Stock Total'


# =====================================================================
# Enregistrement des autres modèles
# =====================================================================
admin.site.register(Categorie)
admin.site.register(Fournisseur)
admin.site.register(LieuStockage)
admin.site.register(Stock)
admin.site.register(StockMovement)
admin.site.register(Facture)
admin.site.register(LigneFacture)
admin.site.register(Paiement)