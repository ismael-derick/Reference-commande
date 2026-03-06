# *- coding: utf-8 -*-

from odoo import models, fields, api


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    ref_commande = fields.Char(string='Référence Commande',)

    #fonction pour ajouter la ref_commande aux mouvements de stock créés à partir de la ligne de commande d'achat
    def _prepare_stock_moves(self, picking): 
        propager = super()._prepare_stock_moves(picking)
        for move_vals in propager:
            move_vals['ref_commande'] = self.ref_commande
        return propager
    
    #fonction pour propage la valeur de ref_commande sur la facture fournisseur
    def _prepare_account_move_line(self, move):
            val_commande = super()._prepare_account_move_line(move)
            val_commande['ref_commande'] = self.ref_commande
            return val_commande


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    ref_commande = fields.Char(string='Référence Commande')
    #fonction pour ajouter la ref_commande aux mouvements de stock créés à partir de la ligne de commande vente
    def _prepare_procurement_values(self):
        propager = super()._prepare_procurement_values()
        propager.update({
            'ref_commande': self.ref_commande,
        })
        return propager
    
    #fonction pour propage la valeur de ref_commande sur la facture client
    def _prepare_invoice_line(self, **optional_values):
        val_commade = super()._prepare_invoice_line(**optional_values)
        val_commade.update({
            'ref_commande': self.ref_commande,
        })
        return val_commade


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    ref_commande = fields.Char(string='Référence Commande')
    
    # fonction pour prépare les valeurs pour une ligne de mouvement 
    def _prepare_move_line_vals(self, quantity=None, reserved_quant=None):
        vals = super()._prepare_move_line_vals(quantity, reserved_quant)
        vals['ref_commande'] = self.ref_commande
        return vals

    # fonction pour propage ajouter a référence de commande (ref_commande) à chaque entrée agrégée afin que la référence suive les lignes agrégées.
    def _get_aggregated_product_quantities(self, **kwargs):
        aggregated_move_lines = super()._get_aggregated_product_quantities(**kwargs)# Appel de la méthode parente
        ref_commande = self.move_id.ref_commande or False
        if ref_commande:
            for line_key, line_data in aggregated_move_lines.items():
                line_data['ref_commande'] = ref_commande
        return aggregated_move_lines


class StockRule(models.Model):
    _inherit = 'stock.rule'
    
    #fonction pour propage la valeur de ref_commande sur les mouvements de stock créés à partir de la règle de réapprovisionnement
    def _get_stock_move_values(self, product_id, product_qty, product_uom, location_dest_id,name, origin, company_id, values):
        ref_values = super()._get_stock_move_values(product_id, product_qty, product_uom, location_dest_id,name, origin, company_id, values)
        ref_commande = values.get('ref_commande')
        if ref_commande:
            ref_values['ref_commande'] = ref_commande
        return ref_values
   
    
class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    ref_commande = fields.Char(string='Référence Commande')
    #fonction pour propage la valeur de ref_commande sur les lignes de facture créées à partir de la ligne de commande vente
    def _prepare_invoice_line_from_so_line(self, line):
        ref_commandeLine = super()._prepare_invoice_line_from_so_line(line)
        ref_commandeLine['ref_commande'] = line.ref_commande
        return ref_commandeLine


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    ref_commande = fields.Char(string='Référence Commande')
    

class AccountMove(models.Model):
    _inherit = 'account.move'

    ref_commande = fields.Char(string="Référence commande")


class StockMove(models.Model):
    _inherit = 'stock.move'

    ref_commande = fields.Char(string='Référence Commande')