---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Features for high-density deployments"
title: "Disabling low data rates"
pages: [352, 353]
---

# Disabling low data rates

<!-- page 352 -->

Wi-Fi protocols such as 802.11a/b/g/n support several data rates. Management and control frames are typically sent at the lowest Basic data rate. Clients with poor RSSI also tend to switch to lower data rates to maintain connectivity, but this leads to more airtime consumption. This also results in sticky clients that fail to roam to more optimal APs. By disabling the lowest rates, you can conserve airtime, force clients to roam sooner, and allow the channel to serve more users.

For more information about configuring data rates, see Configuring data rates on page 61.

**To configure data rates for 802.11a/b/g/n - GUI:**

**1.** Enable Advanced Wireless Features on page 206. **2.** Navigate to *WiFi & Switch Controller > SSIDs* and create or edit an SSID. **3.** Under *Advanced Settings*, expand *Advanced rate controls* (see Advanced SSID options on page 222) and select which data rates you want to enable.

For 802.11a and 802.11bg data rates, you can select the following options:

- *Mandatory*: Clients must support this data rate in order to associate with an access point on the controller.

- *Supported*: Any associated clients that support this data rate may communicate with the access point using that rate. However, the clients are not required to be able to use this rate in order to associate. For 802.11n you can select the MCS on each spatial stream. **4.** When you are finished, click *OK*.

<!-- page 353 -->

**Examples of setting basic and supported rates for 802.11a/b/g/n - CLI:**

```
config wireless-controller vap
  edit <vap_name>
    set rates-11a 24-basic 36 48 54
    set rates-11bg 12-basic 24 36 48 54
    set rates-11n-ss12 mcs2/1 mcs3/1 mcs4/1 mcs5/1 mcs6/1 mcs7/1 mcs8/2 mcs9/2 mcs10/2 mcs11/2
mcs12/2 mcs13/2 mcs14/2 mcs15/2
    set rates-11n-ss34 mcs17/3 mcs18/3 mcs19/3 mcs20/3 mcs21/3 mcs22/3 mcs23/3 mcs24/4 mcs25/4
mcs26/4 mcs27/4 mcs28/4 mcs29/4 mcs30/4 mcs31/4
  next
end
```
