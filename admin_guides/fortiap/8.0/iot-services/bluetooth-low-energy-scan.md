---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "IoT services"
title: "Bluetooth Low Energy scan"
pages: [471, 472]
---

# Bluetooth Low Energy scan

<!-- page 471 -->

For FortiAPs with built-in Bluetooth radios, the FortiGate can configure FortiAP Bluetooth Low Energy (BLE) scan and integrate with several BLE Beacon profiles. To see which FortiAP models support BLE scanning, refer to the FortiAP Data Sheets.

Once a BLE profile is configured using `config wireless-controller ble-profile`, you can then assign it to a FortiAP profile.

**To assign a BLE profile to a FortiAP profile - CLI:**

```
config wireless-controller wtp-profile
  edit <name>
    set ble-profile <name>
  next
end
```

You can also configure BLE report intervals.

**To configure BLE report intervals - CLI:**

```
config wireless-controller timers
  set ble-scan-report-intv 30
end
```

<!-- page 472 -->
