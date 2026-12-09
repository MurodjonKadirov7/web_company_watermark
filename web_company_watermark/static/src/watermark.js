import { registry } from "@web/core/registry";
import { user } from "@web/core/user";
import { url } from "@web/core/utils/urls";

registry.category("services").add("company_watermark", {
    start() {
        const company = user.activeCompany;
        if (!company) {
            return;
        }
        const logo = url(`/web/image/res.company/${company.id}/logo`);
        document.body.style.setProperty("--o-company-watermark", `url("${logo}")`);
    },
});
