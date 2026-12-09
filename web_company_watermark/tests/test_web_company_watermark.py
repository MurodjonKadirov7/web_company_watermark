from odoo.tests import HttpCase, TransactionCase, new_test_user, tagged

# 1x1 PNG
PIXEL = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
PREFIX = '/web_company_watermark/static/src/'


@tagged('post_install', '-at_install')
class TestCompanyWatermarkAssets(TransactionCase):

    def _bundle(self, name):
        return self.env['ir.qweb']._get_asset_bundle(name)

    def test_backend_bundle(self):
        bundle = self._bundle('web.assets_backend')
        self.assertIn(PREFIX + 'watermark.js', [a.url for a in bundle.javascripts])
        self.assertIn(PREFIX + 'watermark.scss', [a.url for a in bundle.stylesheets])

    def test_dark_bundle(self):
        bundle = self._bundle('web.assets_web_dark')
        self.assertIn(PREFIX + 'watermark.dark.scss', [a.url for a in bundle.stylesheets])

    def test_service_reads_the_company_logo(self):
        # servis transpile bo'ladi va faol kompaniya logotipining URL'ini beradi
        js = next(a for a in self._bundle('web.assets_backend').javascripts if a.url == PREFIX + 'watermark.js')
        self.assertIn('"company_watermark"', js.content)
        self.assertIn('/web/image/res.company/', js.content)
        self.assertIn('--o-company-watermark', js.content)


@tagged('post_install', '-at_install')
class TestCompanyWatermarkLogo(HttpCase):

    def test_logo_url_for_an_ordinary_user(self):
        # fon uchun so'raladigan URL har bir ichki foydalanuvchiga ochiq bo'lishi kerak
        company = self.env.ref('base.main_company')
        company.logo = PIXEL
        new_test_user(self.env, 'wcw.user', groups='base.group_user', password='Wcw-Pass-123')
        self.authenticate('wcw.user', 'Wcw-Pass-123')
        res = self.url_open(f'/web/image/res.company/{company.id}/logo')
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.headers['Content-Type'].startswith('image/'))
        self.assertTrue(res.content)
