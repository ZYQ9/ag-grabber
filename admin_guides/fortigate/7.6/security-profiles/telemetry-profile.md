---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Security Profiles"
title: "Telemetry profile"
pages: [2374, 2377]
---

# Telemetry profile

<!-- page 2374 -->

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 127. See also *FortiTelemetry Administration Guide*.

Telemetry profiles are used by FortiTelemetry agent(s). Telemetry profiles instruct FortiTelemetry agent(s) what predefined applications to monitor.

A telemetry profile must be configured in a firewall policy to create a telemetry policy. See Telemetry policy on page 1863 for more information.

**To view Telemetry profiles:**

**1.** Go to *Security Profiles > Telemetry Profile*. The list of telemetry profiles is displayed, including a *default* telemetry profile. **2.** Select a profile to access additional buttons, such as *Edit*, *Clone*, *Delete*, and *More*. **3.** Select the *default* profile, and click *Edit*. The *Telemetry Profile* pane opens. The default profile monitors the following predefined applications: Google docs, Microsoft 365, and Salesforce. No SLA targets are defined.

**4.** Select an application, and click *Edit*. The *Profile Application* pane opens.

<!-- page 2375 -->

**5.** Enable *SLA Targets* to view what data will be collected. Although you can enable and set SLA targets, the functionality does not work yet

**6.** Click *OK* to save profile application settings. **7.** Click *OK* to save telemetry profile settings.

## Predefined applications

FortiOS 7.6.9 includes the following SaaS applications that FortiTelemetry agents can monitor:

| • Adobe • Atlassian Cloud • Dropbox | • Google Maps • Go To Meeting • Microsoft 365 | • Slack • Twilio • Webex |
|---|---|---|

<!-- page 2376 -->

| • Elastic Search • Google Docs • Google Drive | • Microsoft SharePoint • Microsoft Teams • Sales Force | • Yahoo • Zendesk • Zoom |
|---|---|---|

On the FortiTelemetry Controller, use the `config telemetry-controller application predefine` command to view the list.

## Creating telemetry profiles

This topic applies only to a FortiGate acting as a FortiTelemetry Controller with *FortiTelemetry* enabled on the *System > Feature Visibility* page. For a summary of FortiTelemetry-related tasks that you can do in FortiOS, see FortiTelemetry on page 127. See also *FortiTelemetry Administration Guide*.

FortiOS includes a *default* telemetry security profile. You can edit or clone the profile, or you can create a new profile.

Although you can enable SLA targets, the functionality does not work yet.

**To edit the default telemetry profile in the GUI:**

**1.** Go to *Security Profiles > Telemetry Profile*. **2.** Select the default profile, and click *Edit*. The profile opens for editing. **3.** Enter your changes, and click *OK* to save the changes.

**To clone a telemetry profile in the GUI:**

**1.** Go to *Security Profiles > Telemetry Profile*. **2.** Select a profile, and click *Clone*. The profile opens for editing. **3.** Set *Name* to a unique name. **4.** Enter your changes, and click *OK* to save the new profile.

**To create a telemetry profile in the GUI:**

**1.** Go to *Security Profiles > Telemetry Profile*, and click *Create New*. **2.** Enter a name and optional comment for the profile. **3.** In the *Monitored Applications* section, add to the profile the applications to monitor: **a.** Click *Create New*. **b.** Choose the *Monitor* status for the application:

- Choose *Enabled* to monitor the application.

- Choose *Disabled* to disable monitoring of the application. **c.** From the *Applications* dropdown, select a predefined application to monitor. See Predefined applications on page 2375 for more information. **d.** Set the monitoring *Interval* in milliseconds. **e.** Enable *SLA Targets* to view what data will be collected. Although you can enable and set SLA targets, the functionality does not work yet.

<!-- page 2377 -->

> **Application level metrics**:

| Experience score | Overall application experience score threshold between 0 and 10. Experience scores are categorized as follows: • Good: 8 to 10 • OK: 5 to 8 • Poor: 3 to 5 • Broken: 0 to 3 |
|---|---|
| Failure rate | Failure rate threshold for monitoring HTTP requests as a percentage (%). |
| Time to first byte | Time to first byte threshold monitor requests in milliseconds (ms). |
| Application total download time | Application total download time threshold for monitoring HTTP requests in milliseconds (ms). |
| Application throughput | The throughput threshold for monitoring HTTP requests in megabytes (MBps). |

> **Network level metrics**:

| Latency | Average latency threshold for network probes in milliseconds (ms). |
|---|---|
| Jitter | Jitter threshold for network probes in milliseconds (ms). |
| Packet loss | Packet-loss threshold for network probes as a percentage. |
| TCP round trip time | TCP round trip time threshold for monitoring HTTP requests in milliseconds (ms). |
| 95% DNS resolving time | DNS resolving time threshold for monitoring HTTP requests in milliseconds. |
| 95% TLS handshake time | TLS time threshold in milliseconds. |

**f.** Click *OK* to save the monitored application. **g.** Repeat the steps to include additional applications as needed in the profile. **4.** Click *OK* to save the telemetry profile.
