{
    'name': 'Gestion Clients et Fournisseurs',
    'version': '1.0',
    'author': 'Yosr',
    'category': 'Sales',
    'summary': 'Gestion des partenaires',
    'license': 'LGPL-3',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/client_views.xml',
        'views/fournisseur_views.xml',
        'views/menu_views.xml',
    ],

    'images': ['static/description/icon.png'],
    'installable': True,
    'application': True,
    'auto_install': False,
}
