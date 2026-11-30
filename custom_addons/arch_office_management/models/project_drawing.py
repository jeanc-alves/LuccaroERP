# -*- coding: utf-8 -*-
from odoo import fields, models


class ArchProjectDrawing(models.Model):
    _name = 'arch.project.drawing'
    _description = 'Prancha ou Desenho Técnico Arquitetônico'
    _order = 'code asc, revision desc'

    name = fields.Char(
        string='Título da Prancha',
        required=True,
    )
    code = fields.Char(
        string='Código (ex: ARQ-01)',
        required=True,
    )
    revision = fields.Char(
        string='Revisão',
        default='R00',
        required=True,
    )
    discipline = fields.Selection(
        [
            ('architecture', 'Arquitetura Geral'),
            ('structural', 'Estrutura / Fundação'),
            ('electrical', 'Instalações Elétricas'),
            ('hydraulic', 'Instalações Hidrossanitárias'),
            ('hvac', 'Climatização / Exaustão'),
            ('landscape', 'Paisagismo'),
            ('interior', 'Detalhamento de Interiores'),
            ('fire_safety', 'Prevenção e Combate a Incêndio'),
        ],
        string='Disciplina',
        default='architecture',
        required=True,
    )
    scale = fields.Selection(
        [
            ('1_20', '1:20 (Detalhamento)'),
            ('1_25', '1:25 (Detalhamento)'),
            ('1_50', '1:50 (Plantas/Cortes)'),
            ('1_100', '1:100 (Implantação)'),
            ('1_200', '1:200 (Situação)'),
            ('various', 'Escalas Múltiplas'),
        ],
        string='Escala Principal',
        default='1_50',
    )
    project_id = fields.Many2one(
        'project.project',
        string='Projeto',
        required=True,
        ondelete='cascade',
    )
    responsible_user_id = fields.Many2one(
        'res.users',
        string='Arquiteto Responsável',
        default=lambda self: self.env.user,
    )
    status = fields.Selection(
        [
            ('draft', 'Em Elaboração'),
            ('internal_review', 'Revisão Interna / Coordenação'),
            ('client_approval', 'Aprovação do Cliente'),
            ('released', 'Liberado para Obra (Executivo)'),
            ('as_built', 'As Built'),
            ('obsolete', 'Obsoleta / Substituída'),
        ],
        string='Status da Prancha',
        default='draft',
    )
    delivery_date = fields.Date(
        string='Data da Entrega / Emissão',
        default=fields.Date.context_today,
    )
    notes = fields.Text(
        string='Observações e Alterações da Revisão',
    )
