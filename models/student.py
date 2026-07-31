from odoo import models, fields, api


class Student(models.Model):
    _name = 'student.management'
    _description = 'Student Management'
    _rec_name = 'name'

    student_id = fields.Char(string='Student ID', required=True)
    name = fields.Char(string='Name', required=True)
    email = fields.Char(string='Email', required=True)
    department_name = fields.Char(string='Department Name', required=True)
    session = fields.Char(string='Session', required=True, help="Example: 2020-21")
    blood_group = fields.Selection(
        [
            ('a+', 'A+'),
            ('a-', 'A-'),
            ('b+', 'B+'),
            ('b-', 'B-'),
            ('ab+', 'AB+'),
            ('ab-', 'AB-'),
            ('o+', 'O+'),
            ('o-', 'O-'),
        ],
        string='Blood Group',
        required=False,
    )

    _sql_constraints = [
        ('student_id_unique', 'unique(student_id)', 'Student ID must be unique!'),
    ]