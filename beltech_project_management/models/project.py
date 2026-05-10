from odoo import models, fields


class BelTechProject(models.Model):
    _name = "beltech.project"
    _description = "Project Management for BelTech"

    name = fields.Char(string="Project Title", required=True)

    manager = fields.Char(string="Project Manager")

    budget = fields.Float(string="Budget")

    status = fields.Selection([
        ('draft', 'Draft'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed')
    ], string='Status', default='draft')

    description = fields.Text(string='Description')