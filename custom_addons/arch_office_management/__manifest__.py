# -*- coding: utf-8 -*-
{
    'name': 'Gestão de Escritórios de Arquitetura',
    'version': '18.0.1.0.0',
    'summary': 'Módulo ERP customizado para escritórios de arquitetura e urbanismo',
    'description': """
Módulo de Gestão para Escritórios de Arquitetura:
================================================
- Gestão de Projetos Arquitetônicos por Fases (Estudo Preliminar, Anteprojeto, Projeto Legal, Executivo, Obra)
- Controle de Pranchas Técnicas, Disciplinas e Revisões (DWG, BIM/IFC, PDF)
- Apontamento de Horas (Timesheets) por Atividade Arquitetônica
- Controle de RRT (Registro de Responsabilidade Técnica) / ART
- Medições e Faturamento de Honorários por Entrega de Etapa
    """,
    'category': 'Services/Architecture',
    'author': 'Jean Alves',
    'website': 'https://github.com/jeanc-alves',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'project',
        'hr_timesheet',
        'analytic',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/project_stage_data.xml',
        'views/project_views.xml',
        'views/project_drawing_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
