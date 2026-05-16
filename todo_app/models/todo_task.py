from odoo import models, fields


class ToDoList(models.Model):
    _name = 'todo.task'
    _description = 'To-Do List'

    name = fields.Char(string="Task Name", required=True)

    description = fields.Text(string="Description")

    is_done = fields.Boolean(string="Done", default=False)

    deadline = fields.Date(string="Deadline")

    priority = fields.Integer(string="Priority Level")

    state = fields.Selection([
        ('draft', 'Draft'),
        ('onprogress', 'Onprogress'),
        ('done', 'Done')
    ], string='Status', default='draft')