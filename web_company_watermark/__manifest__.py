# Copyright todoo.uz. License LGPL-3.
{
    "name": "Company Logo Watermark | Backend Background Logo",
    # 20.0.1.0.0: the logo of the active company lies faintly in the
    #             middle of every backend page; it follows the logo on the
    #             company form.
    "version": "20.0.1.0.0",
    "category": "Extra Tools",
    "summary": "Company logo watermark: the logo of the current company lies faintly in the middle "
    "of every Odoo backend page as a background; follows the company switcher, "
    "no configuration",
    "description": """
Company Logo Watermark
======================
The logo of the company you are working in lies faintly in the middle of
every backend page: lists, forms, kanban, dashboards and settings. It is the
logo of the company form (Settings > Users & Companies > Companies), so
changing the logo there changes the watermark, and switching to another
company shows that company's logo.

* very light (6% opacity), centred, 45% of the screen height;
* never in the way: clicks go through it, and PDF reports do not carry it;
* works with the dark mode of Odoo Enterprise;
* nothing to configure, depends on ``web`` only.
""",
    "author": "todoo.uz",
    "website": "https://todoo.uz",
    "support": "info@todoo.uz",
    "license": "LGPL-3",
    "images": ["static/description/banner.png"],
    "depends": ["web"],
    "assets": {
        "web.assets_backend": [
            "web_company_watermark/static/src/watermark.js",
            "web_company_watermark/static/src/watermark.scss",
        ],
        "web.assets_web_dark": [
            "web_company_watermark/static/src/watermark.dark.scss",
        ],
    },
    "installable": True,
    "application": False,
    "auto_install": False,
}
