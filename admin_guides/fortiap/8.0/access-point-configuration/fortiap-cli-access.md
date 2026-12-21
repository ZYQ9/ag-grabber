---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "FortiAP CLI access"
pages: [251, 252]
---

# FortiAP CLI access

<!-- page 251 -->

This section explains how to access the FortiAP CLI through the FortiAP Ethernet port or the FortiGate.

## Accessing the FortiAP CLI through the FortiAP Ethernet port

The FortiAP unit has a CLI through which some configuration options can be set.

**To access the FortiAP CLI through the FortiAP Ethernet port:**

**1.** Connect your computer to the FortiAP Ethernet interface, either directly with a cross-over cable or through a separate switch or hub. **2.** Change your computer IP address to 192.168.1.3 **3.** Using SSH, connect to IP address 192.168.1.2. **4.** Ensure that FortiAP is in a private network with no DHCP server for the static IP address to be accessible. **5.** Log into the FortiAP. The default login is username *admin* and no password. **6.** When promoted, configure a password. **7.** Enter commands, as needed. **8.** Save the configuration by entering the following command:

```
cfg –c .
```

<!-- page 252 -->
**9.** Unplug the FortiAP and then plug it back in, in order for the configuration to take effect.

## Accessing the FortiAP CLI through the FortiGate

After the FortiAP has been installed, physical access to the unit can be inconvenient. You can access the FortiAP CLI of a connected FortiAP unit through the FortiGate unit that controls it.

**To access the FortiAP CLI through the FortiGate:**

**1.** In the FortiGate GUI, go to *WiFi and Switch Controller > Managed FortiAPs*. **2.** Right click the row of the FortiAP that you want to connect to and then select *>_ Connect to CLI*. *The CLI Console window opens.* **3.** Enter the FortiAP password.

After authorizing the FortiAP, the FortiGate automatically assigns a FortiAP password if there is not already a password assigned. If you do not know the password, you can edit the AP, enable *Override AP Login Password*, and then set a new password for the AP.

**4.** When you are finished using the FortiAP CLI, enter `exit`. **5.** To close the CLI Console window, click the X in the top right corner of the window.
