import { registry } from "@web/core/registry";
import { url } from "@web/core/utils/urls";

// 18: `user.activeCompany` yo'q; faol kompaniya `company` servisida
// (web/static/src/webclient/company_service.js:89-91, :145).
registry.category("services").add("company_watermark", {
    dependencies: ["company"],
    start(env, { company }) {
        const current = company.currentCompany;
        if (!current) {
            return;
        }
        const logo = url(`/web/image/res.company/${current.id}/logo`);
        document.body.style.setProperty("--o-company-watermark", `url("${logo}")`);
    },
});
