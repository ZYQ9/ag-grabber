---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Configuring control message off-loading"
pages: [360, 360]
---

# Configuring control message off-loading

<!-- page 360 -->

Users can configure control message off-loading to optimize performance. This is especially useful in environments where the AP count is from 300 to 350 (with a device count between 1500 and 3000), where existing users are disconnected and unable to reauthenticate due to high CPU usage. This feature includes aeroscout enhancements.

**Syntax**

```
config wireless-controller global
   set control-message-offload {evp-frame | areoscout-tag | ap-list | sta-list | sta-cap-list |
         stats | aeroscout-mu}
end
config wireless-controller wtp-profile
   edit <name>
      set control-message-offload {enable | disable}
         config lbs
         set ekahau-blink-mode {enable | disable}
         set aeroscout {enable | disable}
         set aeroscout-server-ip <address>
         set aeroscount-server-port <UDP listening port>
         set aeroscout-mu {enable | disable}
   end
end
```
