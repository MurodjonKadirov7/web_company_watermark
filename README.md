# Company Logo Watermark

A free Odoo 20 module: the logo of the company you are working in lies
faintly in the middle of every backend page.

![Company Logo Watermark](web_company_watermark/static/description/banner.png)

- It is the logo of the company form (Settings > Users & Companies >
  Companies): changing the logo there changes the watermark.
- Switching to another company shows that company's logo.
- Very light (6% opacity), centred, 45% of the screen height; clicks go
  through it, and PDF reports, emails and the website do not carry it.
- With the dark mode of Odoo Enterprise the logo is inverted to stay faint.
- Odoo 20 Community and Enterprise; depends on `web` only. Nothing to
  configure.

## Installation

Download the module from Odoo Apps, copy the `web_company_watermark` folder
into a directory on your `addons_path`, restart Odoo, update the Apps list and
install **Company Logo Watermark**.

## Usage

1. Set the company logo: **Settings > Users & Companies > Companies**.
2. Reload the page: the logo lies behind every backend page.

## License

LGPL-3. See [LICENSE](LICENSE).

## Author

[todoo.uz](https://todoo.uz)
