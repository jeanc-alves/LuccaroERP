# -*- coding: utf-8 -*-
from odoo import fields, models


class ArchTimesheet(models.Model):
    _inherit = 'account.analytic.line'

    arch_activity_type = fields.Selection(
        [
            ('briefing', 'Briefing e Levantamento Métrico/Topográfico'),
            ('concept', 'Concepção e Estudo de Massa'),
            ('3d_modeling', 'Modelagem 3D / Renderização'),
            ('2d_drafting', 'Desenho Técnico 2D / CAD'),
            ('bim_coordination', 'Coordenação e Compatibilização BIM'),
            ('specifications', 'Especificação de Materiais e Memorial'),
            ('client_meeting', 'Reunião com Cliente / Apresentação'),
            ('city_hall', 'Trâmites em Órgãos Públicos / Prefeitura'),
            ('site_visit', 'Visita Técnica e Acompanhamento de Obra'),
        ],
        string='Tipo de Atividade de Arquitetura',
        help='Classificação da hora técnica para análise de custos e produtividade',
    )
