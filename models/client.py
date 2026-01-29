from odoo import models, fields # type: ignore

class Client(models.Model):
    _name = 'gestion.client'  # Nom technique du modèle
    _description = 'Client'   # Optionnel mais conseillé

    name = fields.Char(string='Nom', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Téléphone')
    address = fields.Text(string='Adresse')

    fournisseur_ids = fields.Many2many(
        'gestion.fournisseur',     # Modèle lié
        'client_fournisseur_rel',  # Table intermédiaire
        'client_id',               # Colonne client
        'fournisseur_id',          # Colonne fournisseur
        string='Fournisseurs associés'
    )