{
    'name': 'Employee Productivity Tracker',
    'version': '1.0',
    'author': 'Irfani Fridana',
    'summary': 'Track daily employee productivity and show aggregates',
    'depends': ['base', 'hr'],
    'data': [
        'security/ir.model.access.csv',
        'views/productivity_views.xml',
        'views/hr_employee_views.xml',
    ],
    'license': 'LGPL-3',
    'installable': True,
    'application': True,
}
