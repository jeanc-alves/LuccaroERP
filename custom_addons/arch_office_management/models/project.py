# -*- coding: utf-8 -*-
from odoo import fields, models


class ArchProject(models.Model):
    _inherit = 'project.project'

    is_architectural = fields.Boolean(
        string='Projeto de Arquitetura',
        default=True,
        help='Indica se o projeto segue o fluxo de projeto arquitetônico',
    )
    rrt_art_number = fields.Char(
        string='Número do RRT / ART',
        help='Registro de Responsabilidade Técnica (CAU/CREA)',
    )
    built_area = fields.Float(
        string='Área Construída (m²)',
        digits=(12, 2),
        help='Área total projetada do imóvel ou intervenção',
    )
    land_area = fields.Float(
        string='Área do Terreno (m²)',
        digits=(12, 2),
    )
    project_typology = fields.Selection(
        [
            ('residential_single', 'Residencial Unifamiliar'),
            ('residential_multi', 'Residencial Multifamiliar'),
            ('commercial', 'Comercial / Varejo'),
            ('corporate', 'Corporativo / Escritórios'),
            ('institutional', 'Institucional / Público'),
            ('interior', 'Design de Interiores'),
            ('urbanism', 'Urbanismo / Loteamento'),
        ],
        string='Tipologia do Projeto',
        default='residential_single',
    )
    city_hall_protocol = fields.Char(
        string='Protocolo Prefeitura',
        help='Número do processo de aprovação de projeto na prefeitura',
    )
    city_hall_status = fields.Selection(
        [
            ('not_submitted', 'Não Protocolado'),
            ('analysis', 'Em Análise'),
            ('requirements', 'Comunique-se / Exigências'),
            ('approved', 'Aprovado / Alvará Emitido'),
            ('rejected', 'Indeferido'),
        ],
        string='Status na Prefeitura',
        default='not_submitted',
    )
    drawing_ids = fields.One2many(
        'arch.project.drawing',
        'project_id',
        string='Pranchas e Documentos Técnicos',
    )
    drawing_count = fields.Integer(
        string='Qtd. Pranchas',
        compute='_compute_drawing_count',
    )

    def _compute_drawing_count(self):
        for rec in self:
            rec.drawing_count = len(rec.drawing_ids)
