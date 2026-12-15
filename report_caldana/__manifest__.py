# Copyright (C) 2025 - ATSTi
# License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html

{
    'name': 'Relatórios personalizados para o Caldana',
    'version': '16.0',
    'category': 'Others',
    'license': 'AGPL-3',
    'sequence': 2,
    'summary': 'ATSTi Soluções',
    'description': """
            Relatorio personalizado para o Caldana
    """,
    'author': 'ATSTi,Odoo Community Association (OCA)',
    'maintainer': 'OtavioAndretta <otavio12257@gmail.com>',
    'website': '',
    'depends': [
        'sale',
        'account',
        'point_of_sale',
    ],
    'data': [
        'report/report_external_inherit.xml',
        'report/report_faturas_inherit.xml',
        'views/account_move.xml'
    ],
    "assets": {
        "point_of_sale.assets": [
            "report_caldana/static/src/xml/OrderReceipt.xml",
        ],
    },
    'installable': True,
    'application': False,
}
