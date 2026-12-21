---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Agentless VPN"
title: "Showing the Agentless VPN web portal login page in the browser's language"
pages: [3805, 3806]
---

# Showing the Agentless VPN web portal login page in the browser's language

<!-- page 3805 -->

By default, the browser's language preference is automatically detected and used by the Agentless VPN web portal login page. The system language can be used by changing the settings on the *Agentless VPN Settings* page of the GUI or disabling `browser-language-detection` in the CLI:

```
config vpn ssl settings
    set browser-language-detection disable
end
```

In this example, the *agentlessvpnadmin* user account is used for Agentless VPN connections on the *testportal1* Agentless VPN portal. The account is shared by users from different countries that use different browsers and different languages in their browsers. The user on PC1 uses Chrome in English, and the user on PC2 uses Edge

<!-- page 3806 -->

in Simplified Chinese. When a user logs in to the Agentless VPN portal, all pages are shown in the same language as their browser.

**To configure the Agentless VPN portal to use the client's browser language:**

**1.** Ensure Agentless VPN is enabled on *testportal1* portal.

```
config vpn ssl web portal
    edit "testportal1"
        set web-mode enable
    next
end
```

**2.** Set the language preference: **a.** Go to *VPN > Agentless VPN Settings*. **b.** Set *Language* to *Browser Preference*. **c.** Click *Apply*. **3.** Add the *agentlessvpnadmin* user to the policy used by the Agentless VPN portal.

**4.** Confirm that the configuration works:

- When the user on PC1 logs in to the Agentless VPN portal using Chrome in English, all of the pages are shown in English.

- When the user on PC2 logs in to the Agentless VPN portal using Edge in Simplified Chinese, all of the pages are shown in Simplified Chinese.
