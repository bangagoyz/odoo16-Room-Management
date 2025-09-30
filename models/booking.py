from odoo import models, fields, api
from datetime import datetime

class BookingRooms(models.Model):
    _name = "booking.rooms"
    _inherit = 'mail.thread'
    _description = "Book a Room"

    room_id = fields.Many2one('room.booking.room', string="Ruangan", required = True)
    book_name = fields.Char(string="Nama Pemesan", required=True)
    booking_date = fields.Datetime(string="Dipesan Untuk Tanggal", required=True)
    booking_status = fields.Selection([
        ('draft', 'Draft'),
        ('ongoing', 'On Going'),
        ('done', 'Done')
    ], string="Status Pemesanan", default='draft')
    booking_notes = fields.Text(string="Catatan Pemesanan")


