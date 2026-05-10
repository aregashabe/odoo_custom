{
    'name': 'BelTech Project Management',
    'version': '1.0',
    'summary': 'Manage company projects',
    'description': 'Custom module for managing projects',
    'author': 'Aregash',
    'category': 'Project',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/project_views.xml',
    ],
    'installable': True,
    'application': True,
}