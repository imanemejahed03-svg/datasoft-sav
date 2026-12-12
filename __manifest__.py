
{
    'name': 'DATASOFT - SAV Management',
    'version': '1.0.0',
    'summary': 'Gestion des demandes SAV et des interventions techniques',
    'description': """
        Module de gestion du Service Après-Vente :
        demandes SAV, garanties et interventions techniques.
    """,
    'author': 'DATASOFT',
    'category': 'Services',
    'depends': [
        'base',
        'contacts',
        'sale_management',
        'stock',
        'repair',
    ],
    'data': [
        'data/sav_sequence.xml',
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/sav_request_views.xml',
        'views/sav_intervention_views.xml',
        'views/sav_warranty_views.xml',
        'views/sav_statistics_views.xml',
        'views/sav_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
