---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiGuard"
title: "Logging events related to FortiGuard services"
pages: [1095, 1096]
---

# Logging events related to FortiGuard services

<!-- page 1095 -->

You can log a variety of events related to FortiGuard services.

Logging events from the FortiManager system’s built-in FDS requires that you also enable local event logging.

## Logging FortiGuard antivirus and IPS updates

You can track FortiGuard antivirus and IPS updates to both the FortiManager system’s built-in FDS and any authorized FortiGate or FortiMail devices that use the FortiManager system’s FDS.

**To log updates and histories to the built-in FDS:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Antivirus and IPS Settings*; see FortiGuard antivirus and IPS settings on page 1065. **3.** Under the *Advanced* heading, toggle *ON* beside *Log Update Entries from FortiGuard Distribution Server*. **4.** Click *Apply*.

**To log updates to FortiGate devices:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Antivirus and IPS Settings*. **3.** Under the *Advanced* heading, toggle *ON* beside *Log Update Histories for Each FortiGate*. **4.** Click *Apply*.

## Logging FortiGuard web or email filter events

You can track FortiGuard web filtering and email filtering lookup and non-events occurring on any authorized FortiGate or FortiMail device that use FortiManager system’s FDS.

<!-- page 1096 -->

Before you can view lookup and non-event records, you must enable logging for FortiGuard web filtering or email filter events.

**To log rating queries:**

**1.** Go to *FortiGuard > Settings*. **2.** Click the arrow to expand *FortiGuard Web Filter and Email Filter Settings*. **3.** Configure the log settings, the click *Apply*:

> **Log Settings**

| **Log FortiGuard Server** **Update Events** | Enable or disable logging of FortiGuard server update events. |
|---|---|

> **FortiGuard Web Filtering**

| **Log URL disabled** | Disable URL logging. |
|---|---|
| **Log non-URL events** | Logs only non-URL events. |
| **Log all URL lookups** | Logs all URL lookups (queries) sent to the FortiManager system’s built- in FDS by FortiGate devices. |

> **FortiGuard Anti-spam**

| **Log Spam disabled** | Disable spam logging. |
|---|---|
| **Log non-spam events** | Logs email rated as non-spam. |
| **Log all Spam lookups** | Logs all spam lookups (queries) sent to the FortiManager system’s built-in FDS by FortiGate devices. |

> **FortiGuard Anti-virus Query**

| **Log Virus disabled** | Disable virus logging. |
|---|---|
| **Log non-virus events** | Logs only non-virus events. |
| **Log all Virus lookups** | Logs all virus queries sent to the FortiManager system’s built-in FDS by FortiGate devices. |
