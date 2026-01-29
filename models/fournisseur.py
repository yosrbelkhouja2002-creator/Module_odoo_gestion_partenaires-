from odoo import models, fields  # type: ignore
class Fournisseur( models.Model) :
    _name = 'gestion.fournisseur'
    _description = 'Fournisseur'
    _rec_name = 'name'
    
    # Informations de base
    name = fields.Char(string='Nom', required=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Téléphone')
    address = fields.Text(string='Adresse')
    
    # Relation Many2many avec clients
    client_ids = fields.Many2many(
        'gestion.client',
        'client_fournisseur_rel',
        'fournisseur_id',
        'client_id',
        string='Clients associés'
        
    )