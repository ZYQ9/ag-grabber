---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Fabric View"
title: "Fabric Connectors"
pages: [766, 780]
---

# Fabric Connectors

<!-- page 766 -->

You can use FortiManager to create the following types of fabric connectors:

- Core Network Security on page 766

- Other Fortinet Products on page 769

## Core Network Security

You can use the *Fabric Connectors* tab to create the following types of core network security fabric connectors:

- Creating FortiClient EMS connectors on page 766

For information about the FortiSASE connector, see Adding FortiSASE on page 136.

### Creating FortiClient EMS connectors

You can configure a FortiClient EMS connector on FortiManager to retrieve or generate EMS tag addresses from a FortiClient EMS or FortiClient EMS Cloud server.

When a FortiClient EMS connector is configured, FortiManager automatically registers the FortiGate on FortiClient EMS, allowing FortiGate to retrieve dynamic object details from FortiClient EMS. Once the FortiClient EMS connector has been created, you can configure a ZTNA server and use the security posture tags in policies. See Zero Trust Network Access (ZTNA) objects on page 563 and Configuring a ZTNA server on page 566.

**Importing the FortiClient EMS configuration from FortiGate is not supported** You cannot import FortiGate's FortiClient EMS configuration into FortiManager. When an install is performed from FortiManager, the FortiClient EMS connectors configured on FortiManager are installed to the target FortiGate, replacing all existing device-level configurations. When adding a FortiGate to FortiManager with pre-existing connection to FortiClient EMS, you must manually configure a FortiClient EMS connector on FortiManager with matching settings before performing an install.

Fields that support metadata variables are identified with the following magnifying glass icon . See ADOM-level metadata variables on page 545.

FortiClient EMS connectors can also be configured from *Policy & Objects > Security* *Fabric > Fabric Connectors.*

In order for the FortiClient EMS connector to import dynamic object details from FortiClient EMS, FortiClient EMS and FortiOS must be on version 7.0.3 or later.

<!-- page 767 -->

**To create a FortiClient EMS connector:**

**1.** Go to *Fabric View > Fabric Connectors*. **2.** Edit the *FortiClient EMS* connector under *Core Network Security*. The *FortiClient EMS* dialog appears displaying the available EMS connectors. **3.** Select one of the available FortiClient EMS connectors, and click *Edit*. **4.** Fill in the EMS server details, and click *OK*.

| **Name** | Enter a name for the FortiClient EMS connector. |
|---|---|
| **Status** | Set the status of the connector to enabled. |
| **Type** | Select *FortiClient EMS*. |
| **IP/Domain name** | Enter the IP or domain name for the FortiClient EMS. |
| **HTTPS port** | Enter the HTTPS port for the FortiClient EMS. |
| **User Name** | Enter the FortiClient EMS administrator user name. |
| **Password** | Enter the FortiClient EMS administrator password. |
| **EMS Threat Feed** | Toggle ON to allow FortiManager to pull FortiClient malware hash from FortiClient EMS. |
| **Synchronize firewall** **addresses** | Toggle ON to automatically create and synchronize firewall addresses for all EMS tags. |
| **Multi Site** | Enable to retrieve EMS tags with site information when multiple sites are configured on FortiClient EMS. |
| **Advanced Options** | Click to open and configure advanced options for the FortiClient EMS connector. The `source-ip` field supports metadata variables. See ADOM-level metadata variables on page 545. |

**5.** Click *OK* to create the connector. **6.** After the connector has been authenticated, FortiManager will retrieve tags and the certificate-fingerprint from the EMS server. FortiManager will *not* appear on the FortiClient EMS server under Fabric Devices.

**To create a FortiClient EMS Cloud connector:**

**1.** Go to *Fabric View > Fabric Connectors*. **2.** Edit the *FortiClient EMS* connector under *Core Network Security*. The *FortiClient EMS* dialog appears displaying the available EMS connectors. **3.** Select one of the available FortiClient EMS connectors, and click *Edit*. **4.** Fill in the EMS Cloud server details, and click *OK*.

| **Name** | Enter a name for the FortiClient EMS connector. |
|---|---|
| **Status** | Set the status of the connector to enabled. |
| **Type** | Select *FortiClient EMS Cloud*. |
| **Cloud Authentication** **Access Key** | Enter your cloud authentication access key. For more information on creating a cloud authentication access key, see API access keys. |
| **EMS Threat Feed** | Toggle ON to allow FortiManager to pull FortiClient malware hash from FortiClient EMS. |
| **Synchronize firewall** **addresses** | Toggle ON to automatically create and synchronize firewall addresses for all EMS tags. |
| **Multi Site** | Enable to retrieve EMS tags with site information when multiple sites are configured on FortiClient EMS. |
| **Advanced Options** | Click to open and configure advanced options for the FortiClient EMS Cloud connector. The `source-ip` field supports metadata variables. See ADOM-level metadata variables on page 545. |

<!-- page 768 -->

**5.** Click *OK* to create the connector. **6.** Once the connector is configured, FortiManager will appear on the EMS Cloud server under *Administration* *> Fabric Devices*, and you must authorize it before FortiManager is able to retrieve the EMS tags. **7.** Optionally, you can repeat the steps above in another ADOM to add additional FortiClient EMS Cloud instances to the same FortiManager.

**To manually import and view tags from the EMS server:**

**1.** Go to *Fabric View > Fabric Connectors*. **2.** Select *FortiClient EMS* under *Core Network Security*. The *FortiClient EMS* dialog appears. **3.** Select one of the five available FortiClient EMS connectors, and click *Edit*. **4.** Click *Apply & Refresh*. Any changes on the EMS server are dynamically populated on the FortiManager. **5.** Go to *Policy & Objects > Firewall Objects > Security Posture Tag*. You can see imported IP and MAC tags available on the page. See Viewing security posture tags on page 563.

**To use security posture tags imported from the EMS server in a policy:**

**1.** Configure the proxy policy and object settings on FortiManager as required. See Create a new proxy policy on page 443. **2.** Install the ZTNA policy to FortiGate using the *Device Manager* Install Wizard. While performing the installation to FortiGate, FortiManager also installs the digital fingerprint from the EMS server, removing the requirement to authorize the FortiGate on the EMS server. **3.** Confirm that FortiGate is authorized on the EMS server: **a.** Log in on the FortiGate, and go to *Security Fabric > Fabric Connectors > FortiClient EMS*. **b.** Confirm the server details installed on the FortiGate are correct and that the status displays as *Connected*.

<!-- page 769 -->

## Other Fortinet Products

You can use the *Fabric Connectors* tab to create the following types of fabric connectors for other Fortinet products:

- Creating a FortiAIOps connector on page 769

- Creating a FortiTelemetry agent connector on page 779

### Creating a FortiAIOps connector

You can add the FortiAIOps connector to FortiManager to access AI insights from FortiAIOps. The AI Insights dashboard receives updates and information about LAN Edge and SD-WAN managed devices.

This topic includes the following:

- Prerequisites on page 769

- Initial configuration on page 769

- Verifying the connector status on page 774

- Using the FortiAIOps Connector on page 776

- CLI on page 777

### Prerequisites

Before you can enable the FortiAIOps connector, the following prerequisites on FortiManager must be met:

- Enable Fabric Management settings.

- Enable *FortiManager Fabric* Administrative Access for the interface

### Initial configuration

**To use the FortiAIOps Connector:**

**1.** Enable Fabric Management settings on FortiManager. **a.** Go to *System Settings > Fabric Management > Fabric Settings*. **b.** Set the *Status* toggle to the *ON* position. **c.** Set the *Role* as Standalone.

<!-- page 770 -->

**2.** Enable FortiManager Fabric Administrative Access for the interface. **a.** Go to *System Settings > Network*. **b.** Edit the network interface that FortiAIOps will use to connect to FortiManager. **c.** Enable the *FortiManager Fabric* option, and click *OK*.

**3.** Establish the connection from FortiAIOps.

**Activating FortiAIOps from FortiManager**

The FortiAIOps connector cannot be activated on FortiManager without a FortiAIOps setup request. If you attempt to establish the connection from the FortiManager first, a message is displayed to initiate the authorization through FortiAIOps.

<!-- page 771 -->

**a.** On FortiAIOps, go to *Security Fabric > Fabric Connectors*. **b.** Select the FortiManager *Deployment  Mode*. **c.** Click *Connect Now*.

**d.** Enter the following information from your FortiManager:

| **Upstream FortiManager** **IP/FQDN** | Enter the IP address or FQDN of the upstream FortiManager. |
|---|---|
| **Fabric Connector port** | Enter the Fabric Connector port. The default is 8013. |
| **HTTPS Port** | Enter the HTTPS port. The default is 443. |

**e.** Click *Save*. FortiAIOps will connect to the FortiManager and request authorization. **f.** Click *Authorize* to review the FortiManager Certificate.

<!-- page 772 -->

**g.** Review the certificate and then click *Accept* or *Deny*.

**h.** If the FortiManager certificate is accepted, the *FortiManager Authorization* status will be set to *Authorized*, and a FortiAIOps connector setup request will be sent to the FortiManager.

During the FortiManager-side authorization process, the *FortiAIOps* *Authorization* status remains *Pending*.

**4.** Complete the FortiManager FortiAIOps Connector establishment process on the FortiManager.

<!-- page 773 -->

**a.** Open the notification drawer on FortiManager to review the FortiAIOps connector setup request.

**b.** Click the *Details* link in the FortiAIOps connector request notification. **c.** Authorize FortiAIOps by reviewing its credentials, including the *Serial Number*, *IP address*, and *Certificate*, and select the ADOM list to be shared with FortiAIOps (*All ADOMs* or *Specify*).

**d.** Click *Authorize* to accept the credentials, then click *OK* on the *Confirm Action* dialog to complete the FortiAiOps Authorization process.

<!-- page 774 -->

After FortiAIOps authorization, the *Status* changes from *Pending Authorization* to *On*.

**e.** Click *Save* to finalize the FortiAiOps connector establishment process.

### Verifying the connector status

Once a FortiAIOps connector has been successfully added and authorized, you can verify the connector status by going to *Fabric View > Fabric Connectors*.

**To verify the FortiAIOps connector status:**

**1.** Verify the FortiAIOps connector status on FortiManager: **a.** On FortiManager, go to *Fabric View > Fabric Connectors*. The FortiAIOps connector is displayed within the *Other Fortinet Products* category. **b.** You can view the FortiAIOps connector details by double clicking the connector, selecting it and clicking *Edit* in the toolbar, or by hovering your mouse over the connector to view the tooltip.

**2.** Verify the FortiManager Fabric connection on FortiAIOps. **a.** On FortiAIOps, go to *Security Fabric > Fabric Connectors*. If the configuration was successful, the *Status* field will be displayed as *Connected*, and the *FortiManager Authorization* and *FortiAIOps Authorization* fields will be displayed as *Authorized*.

<!-- page 775 -->

**3.** Verify that the shared ADOM list is synchronized between FortiManager and FortiAIOps.

**4.** Verify that the list of FortiGate devices is synchronized between the FortiManager and FortiAIOps.

<!-- page 776 -->

### Using the FortiAIOps Connector

**To use the FortiAIOps connector on FortiManager:**

**1.** Go to *Fabric View > Fabric Connectors*. **2.** Right-click the FortiAIOps connector and click *AI Insights*.

The *AI Insights Dashboard* is displayed. The AI Insights dashboard receives updates and information about LAN Edge and SD-WAN managed devices from FortiAIOps.

<!-- page 777 -->

**3.** The FortiAIOps portal can be accessed from the FortiManager *AI Insights* dashboard. Once clicked you will be prompted to log in to FortiAIOps.

### CLI

FortiAIOps data, including the serial number, IP address, and certificate are displayed in the CSF Authorization Pending List once FortiManager is authorized on FortiAIOps. This can be verified using the `diagnose system` `csf authorization pending-list` command.

```
diagnose system csf authorization pending-list
       Serial
                                               IP Address
                                                                      HA-Members
Appliance
               Path
--------------------------------------------------------------------------------------------------
------------------------------------------------------------------------------------
FAOVMSTM25000000
                        192.168.152.188
                                                                                       fortiaiops
     FMGVMSTM25090000:FAOVMSTM25000000
Certificate:
        Subject:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = FortiAIOps, CN =
FAOVMSTM25000000, emailAddress = support@fortinet.com
        Issuer:
                     C = US, ST = California, L = Sunnyvale, O = Fortinet, OU = Certificate
Authority, CN = fortinet-subca2001, emailAddress = support@fortinet.com
        Valid from:
                     2025-10-09 19:04:24
                                          GMT
        Valid to:
                     2056-05-26 20:48:33
                                          GMT
        Fingerprint: 25:88:13:A4:D8:2A:E7:23:01
        Root CA:
                     No
        Version:
                     3
        Serial Num:
                03:ef:d4:a8:06:39:e9:8c:8d:bc:da
        Extensions:
                Name:
                          X509v3 Basic Constraints
                Critical: yes
                Content:
                CA:FALSE
                Name:
                          X509v3 Subject Key Identifier
                Critical: no
                Content:
                A1:F8:00:78:F4:DA:7A:A9:F2:
                Name:
                          X509v3 Authority Key Identifier
                Critical: no
                Content:
                keyid:98:2B:25:3C:30:CA:2C:2B:56
DirName:/C=US/ST=California/L=Sunnyvale/O=Fortinet/OU=Certificate Authority/CN=fortinet-
ca2/emailAddress=support@fortinet.com
serial:20:01
                Name:
                          X509v3 Key Usage
                Critical: yes
                Content:
                Digital Signature
-----BEGIN CERTIFICATE-----
MIIE9DCCA9ygAwIBAgIUA+/UqAY56YyNvNrG0H4M9ZYN+2MwDQYJKoZIhvcNAQEL
BQAwgasxCzAJBgNVBAYTAlVTMRMwEQYDVQQIEwpDYWxpZm9ybmlhMRIwEAYDVQQH
EwlTdW5ueXZhbGUxETAPBgNVBAoTCEZvcnRpbmV0MR4wHAYDVQQLExVDZXJ0aWZp
Y2F0ZSBBdXRob3JpdHkxGzAZBgNVBAMTEmZvcnRpbmV0LXN1YmNhMjAwMTEjMCEG
CSqGSIb3DQEJARYUc3VwcG9ydEBmb3J0aW5ldC5jb20wIBcNMjUxMDA5MTkwNDI0
WhgPMjA1NjA1MjYyMDQ4MzNaMIGeMQswCQYDVQQGEwJVUzETMBEGA1UECAwKQ2Fs
aWZvcm5pYTESMBAGA1UEBwwJU3Vubnl2YWxlMREwDwYDVQQKDAhGb3J0aW5ldDET
MBEGA1UECwwKRm9ydGlBSU9wczEZMBcGA1UEAwwQRkFPVk1TVE0yNTA5MDAwNTEj
MCEGCSqGSIb3DQEJARYUc3VwcG9ydEBmb3J0aW5ldC5jb20wggEiMA0GCSqGSIb3
DQEBAQUAA4IBDwAwggEKAoIBAQDqtEVB7APBYesNrRbwljr1EskVRnrqJ+OMbeMF
wtO3gYPwClWuz7MKFoMgDl+itkGaIs/IIy9Sgi1rPjdcD4kclYqhMuuUKXIs3djq
uK5eNmH7LUahFaS35In+sKfiucyYIeAM+4zEjIGIH8tbzp6+jWxumWHXSRcwH8LZ
wO5KYpZXsOPnwF66h3zo9YljgkOzv2ph98pcv1AMhciw9tNCJMy8408XpTVYOnoz
jQZLGpNJ3MlmzpDP8s0spbqQT1rdXtwI/WESDdmjOmnE1SRhAgMBAAGjggEXMIIB
EzAMBgNVHRMBAf8EAjAAMB0GA1UdDgQWBBSh+AB49Np6qfL+tdsucyenfKc8GzCB
0wYDVR0jBIHLMIHIgBSYKyU8MMosK1bn2/xZM7PcPVtq16GBq6SBqDCBpTELMAkG
ZTERMA8GA1UEChMIRm9ydGluZXQxHjAcBgNVBAsTFUNlcnRpZmljYXRlIEF1dGhv
cml0eTEVMBMGA1UEAxMMZm9ydGluZXQtY2EyMSMwIQYJKoZIhvcNAQkBFhRzdXBw
b3J0QGZvcnRpbmV0LmNvbYICIAEwDgYDVR0PAQH/BAQDAgeAMA0GCSqGSIb3DQEB
CwUAA4IBAQDIli5L/PnZehrVIU4i3bnHZZgbXJTliBovK/I2ZbjFi6IpRnjiHMBk
7vJY5pU9cd3lSNR4dw96yp0mH1rLBMUPnGauX9aUCbkv3Bxw7GA6LLVRBCDTIRZ9
C8k3dCzsVlFh37dJ4eQ2d0cl6V9mqOuoTxi6wd3MOs1F2RH5Oe9eAU6Uq1UP619L
BVX2gKnZ7yfCXEZrm5B/QKGdYP4cIudUd3+zLgDkcOhH+mWD85hbyZM3NtrE3WD4
zprjrnXv3ET934tsjHMaqMBb2IG1O+eW/jxYtUMzQSD7H49yckSJdogFiCOLe5qj
TZi1nVzrNR/7mf/uFA8h36ULDug01rZl
-----END CERTIFICATE-----
```

<!-- page 779 -->
FortiAIOps data, including the name and serial number, are moved from the *CSF Authorization Pending List* to the *CSF Trusted List* once FortiManager authorizes FortiAIOps. This can be verified using the following `get` `system csf` command.

```
diagnose system csf authorization pending-list
Serial
                        IP Address
                                                HA-Members
                                                                                       Appliance
     Path
--------------------------------------------------------------------------------------------------
---------------
FMG-FortiAIOps-Connector-1-TsT-Special-Build # get system csf
status
                    : enable
upstream
                    : (null)
upstream-port
                    : 8013
group-name
                    : (null)
accept-auth-by-cert : enable
authorization-request-type: certificate
certificate
                    : Fortinet_Local
fabric-workers
                    : 2
ssl-protocol
                    : follow-global-ssl-protocol
trusted-list:
    == [ dump ]
    name: dump
                          serial: dump
                                                 ha-members:
    == [ FAOVMSTM25000000 ]
    name: FAOVMSTM25000000
fabric-connector:
***************************************************
```

### Creating a FortiTelemetry agent connector

For more information on configuring FortiTelemetry agents see Connecting to FortiTelemetry agents in the FortiGate/FortiOS Administration Guide.

<!-- page 780 -->

**To create a FortiTelemetry agent:**

**1.** Go to *Fabric View > Fabric Connectors*. **2.** Right-click on the FortiTelemetry connector and click *Edit*. The *Telemetry Settings* dialog appears. **3.** Click *Create New*. **4.** Configure the following information:

| **Name** | Enter the agent name. The name starts with FTLWIN for Windows agents, FTLMAC for macOS agents and FT100G for hardware agents. |
|---|---|
| **Alias** | (Optional) Enter an alias for the FortiTelemetry agent. |
| **Authorization** | Select *Authorize*. |
| **Agent Profile** | Select an agent profile. Ensure the model configured in the profile matches the type of agent. |
| **Comments** | (Optional) Enter optional comments to help identify the agent. |

**5.** Click *OK*.
