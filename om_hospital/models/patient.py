from odoo import models, fields


class ToDoList(models.Model):
    _name = 'hospital.patient'
    _description = 'hospital management'

    name = fields.Char(string="Name", required=True)
    age = fields.Integer(string="Age")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string='Gender')
    date_of_birth = fields.Date(string="Deadline")
    is_child=fields.Boolean()
    note=fields.Text(string="Note")
    responsible_id = fields.Many2one(
        'res.users',
        string="Responsible User"
    )
   