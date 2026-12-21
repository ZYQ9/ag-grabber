---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "System"
title: "Fortinet Support Tool for capturing incidents"
pages: [4575, 4581]
---

# Fortinet Support Tool for capturing incidents

<!-- page 4575 -->

The Fortinet Support Tool application is used to capture real-time debugging information through a REST API key generated directly on the FortiGate device. It can be installed on Windows from the Microsoft Store and on macOS from the App store.

The program can run in the background for up to 48 hours. This increases the likelihood that it is active during an incident, allowing administrators to gather comprehensive logs and ensuring faster and more efficient troubleshooting.

**To install the Fortinet Support Tool:**

**1.** Open the Microsoft Store or the App Store. **2.** Search for *Fortinet Support Tool*. **3.** Install the tool.

**To generate a support tool key:**

**1.** In the FortiOS GUI, select *Generate Support Tool Key*.

**2.** Configure the *Connect to* (IP/FQDN), *Protocol*, and *Port*, and set when the key will expire..

<!-- page 4576 -->

The Fortinet Support Tool will attempt to connect to this device using the specified IP/FQDN, protocol, and port. **3.** Optionally, configure trusted hosts. **4.** Click *Generate key*.

**5.** Copy the generated key, then click *Close*.

<!-- page 4577 -->

**To create a new capture:**

**1.** Open the Fortinet Support Tool and go to the capture tab.

**2.** Paste the generated key into the field. The connection will start to be established immediately. You can also select *Recent devices* to try to reconnected to a previously used device. **3.** Select the scenario to analyze.

The user interface can only be captured using the Fortinet Support Tool Chrome extension. **4.** Select the daemons to collect logs and apply filters as needed.

<!-- page 4578 -->

**5.** Specify the file name and length of the capture.

**6.** Click *Start capture*. **7.** After the capture completes, or is manually stopped, save the capture file to the computer.

<!-- page 4579 -->

**To view a capture:**

**1.** Click *Select capture file to get started*.

You can also select *Recently viewed* to review a previously opened capture. **2.** Select a capture file with the extensions .fgtcapture, .ftntguicap, or .ftntcap for review. **When playing .fgtcapture or .ftntguicap** files:

- Top-left section: Video frame

- Bottom-left section: Resource chart

- Right section: Tabs including:

- Summary

- Device Info (Config, Crash log, Licenses, Table size, Profiling)

- Client Info

- Logs

<!-- page 4580 -->

**When playing .ftntcap** files:

- Left section: Three resource charts

- Right section: Tabs including:

- Summary

- Device Info (General [Config, Crash log, Table size, Profiling], CLI diagnostics [System, Hardware, Filesystem, HA, Session, Update], REST API responses)

- Logs

**To configure the Fortinet Support Tool general settings:**

**1.** Go to the *Settings* tab.

**2.** Adjust the *Theme* to *Dark* or *Light* (default). **3.** Configure whether or not the application window is automatically maximized when viewing a capture file.

<!-- page 4581 -->

**4.** Click *Clear all application data* to clear all of the application data, such as recent devices or captures.
