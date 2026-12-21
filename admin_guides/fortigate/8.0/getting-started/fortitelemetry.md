---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "FortiTelemetry"
pages: [143, 147]
---

# FortiTelemetry

<!-- page 143 -->

FortiTelemetry provides information about the SaaS user experience based on application and network performance. FortiTelemetry agents send raw application-level and network-level metrics to FortiTelemetry Cloud for data analysis. Based on its analytics, FortiTelemetry Cloud returns to the FortiGate acting as a FortiTelemetry Controller two additional metrics: application experience score and application failure rate. FortiTelemetry Controller presents the metrics on FortiTelemetry monitor pages.

A FortiTelemetry deployment consists of one FortiGate hardware model acting as FortiTelemetry Controller and one or more FortiTelemetry agents:

- The FortiTelemetry Controller manages the agents by onboarding them to the Security Fabric, managing telemetry profiles and policies, and providing monitoring tools to give administrators a view of application

<!-- page 144 -->

metrics and statistics.

- FortiTelemetry agents are on-premise FortiGate-integrated telemetry agents that continuously emulate, monitor, and detect performance metrics across SaaS applications without any user intervention or involvement.

Following is a summary of information available to deploy and configure FortiGate acting as a FortiTelemetry Controller:

**1.** Configure a FortiGate hardware model to act as a FortiTelemetry Controller. See Configuring a FortiTelemetry Controller on page 145. **2.** Deploy FortiTelemetry agents. See the FortiTelemetry Administration Guide for details. **3.** On the FortiTelemetry Controller: **a.** Authorize automatically discovered FortiTelemetry agents. See Connecting to FortiTelemetry agents on page 4930. A telemetry address object is automatically created for each authorized FortiTelemetry agent. **b.** View telemetry addresses, and optionally create telemetry address groups. See Telemetry addresses and address groups on page 2364. **c.** Create a telemetry profile. See Creating telemetry profiles on page 2747. **d.** Create a Telemetry firewall policy, select telemetry addresses or address groups, and select the telemetry profile. See Telemetry policy on page 2176. **e.** Add a FortiTelemetry monitor to view the collected information. See Adding a FortiTelemetry dashboard on page 215. **f.** Enable system event logs for FortiTelemetry. See FortiTelemetry events on page 5382.

For details about FortiOS CLI commands that can be used to configure the FortiTelemetry Controller, see Config CLI commands.

For details about FortiOS CLI commands that can be used to view different properties related to FortiTelemetry, see Get and Diagnose commands.

<!-- page 145 -->

## Configuring a FortiTelemetry Controller

An on-premise FortiGate hardware model running FortiOS 7.6.3 or later can be configured to act as a FortiTelemetry Controller. For information about requirements, see the *FortiTelemetry Administration Guide*.

You must supply and maintain the certificates used by FortiTelemetry Windows agents because they are not included by default.

**To prepare a certificate:**

**1.** Create a certificate authority (CA) certificate using your preferred certificate authority.

- For details about creating a local CA certificate and user certificate using FortiAuthenticator, see Local CAs and End entities, respectively.

- For details about creating a local CA certificate and user certificate using XCA, see Creating certificates with XCA on page 4467.

- For details about creating a local CA certificate and user certificate using Windows Server with Active Directory Certificate Services (AD CS), see Implement and manage Active Directory Certificate Services. **2.** Upload the CA certificate on the FortiGate acting as FortiTelemetry Controller: **a.** Go to *System > Certificates*. **b.** Click *Create/Import > CA Certificate*. **c.** Select *Type* as *File*, and then upload the CA certificate. **d.** Click *OK*. Once uploaded, you will see the certificate under *Remote CA Certificate*. **3.** Using your certificate authority, create a user certificate, so you can import the certificate file to the Windows OS local machine that is hosting the FortiTelemetry Windows agent. The private key information is required, and the user certificate should be of the PFX or p12 file type. See the *FortiTelemetry* *Administration Guide* for details.

**To configure the FortiTelemetry Controller:**

**1.** Enable FortiTelemetry, and specify a data port: Although specified, the data port is not currently used but reserved for a future use.

```
config system global
    set telemetry-controller enable
    set telemetry-data-port 35246
end
```

**2.** Configure the retry interval for FortiTelemetry Cloud and the CA certificate used to validate the identity of the FortiTelemetry Windows agent:

```
config telemetry-controller global
    set region global
    set retry-interval 60
    set telemetry-ca-certificate "CA_Cert_1"
end
```

**3.** Enable telemetry feature visibility in the GUI:

<!-- page 146 -->

```
config system settings
    set gui-fortitelemetry enable
end
```

**4.** Include `fabric` in the FortiGate interface `allowaccess`, and enable automatic discovery of FortiTelemetry agents: This example is for port2.

```
config system interface
    edit "port2"
        set ip 192.168.253.99 255.255.255.0
        set allowaccess ping https ssh snmp http telnet fabric
        set telemetry-discover enable
    next
end
```

Ensure that the interface has an IP address configured when including `fabric` in the interface `allowaccess` setting.

<!-- page 147 -->
