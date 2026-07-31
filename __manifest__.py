{
    'name': 'Student Management',
    'version': '19.0.1.0.0',
    'category': 'Education',
    'summary': 'Manage students with ID, name, email, department, session, blood group',
    'author': 'Tanvir Ahmed',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/student_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}