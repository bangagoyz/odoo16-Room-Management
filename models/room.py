from odoo import api, fields, models
from odoo.odoo.exceptions import ValidationError


class MasterRoom(models.Model):
    _name = "master.rooms"
    _inherit = 'mail.thread'
    _description = "master room"

    name = fields.Char(string= 'Nama Ruangan', required =True, tracking= True)
    room_type = fields.Selection(
        [('meeting room kecil', 'Meeting Room Kecil'),
         ('meeting room besar', 'Meeting Room Besar'),
         ('aula', 'Aula')], string='Tipe Ruangan', tracking=True)
    room_location = fields.Selection(
        [('1a', '1A'),
         ('1b', '1B'),
         ('1c', '1C'),
         ('2a', '2A'),
         ('2b', '2B'),
         ('2c', '2C'),
         ], string='Tipe Ruangan', tracking=True)
    Image = fields.Image(string = 'Foto Ruangan', tracking=True)
    room_capacity = fields.Integer(string = 'Kapasitas Ruangan', tracking=True)
    note = fields.Char(string = 'Keterangan', tracking=True)

    _sql_constraints = [('name_unique', 'unique(name)', 'Nama Ruangan Tidak Boleh Sama')]