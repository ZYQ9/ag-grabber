---
product: "FortiAnalyzer"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/96349350-e847-11f1-831c-8acd96f18539/FortiAnalyzer-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/8.0.3/administration-guide"
chapter: "Incidents & Alerts"
title: "Alert collectors"
pages: [361, 368]
---

# Alert collectors

<!-- page 361 -->

FortiAnalyzer includes an HTTP-based alert ingestion service called Fabric Event Collectors (FEC). This service listens on specified ports, such as 8443, and accepts incoming alerts in JSON format. The alerts are parsed,

<!-- page 362 -->

normalized, enriched, and then displayed in *Alerts* and *Log View*. The system also handles throttling, logging, and supports filtering and suppression. Previously, FortiAnalyzer could not receive or interpret alert data directly from FortiDLP, FortiCNAPP, or similar external systems through HTTP POST/webhook.

This feature improves integration between FortiAnalyzer and other security products. It eliminates the need for external log forwarding systems and provides a centralized, real-time view of multi-product alerts. This enhances alert response, compliance monitoring, and threat correlation capabilities for customers using multiple products.

The alert collectors can be configured and managed in *Incidents & Alerts > Alert Collectors*.

Once the alert collector is configured, you will generate an access token that can be configured in the webhook for the related application to grant access to FortiAnalyzer. After the webhook is configured, the alert collector will ingest logs that can be viewed in *Log View*. These logs will also be used to generate alerts that will be visible in *Alerts*.

**To create an alert collector:**

**1.** Go to *Incidents & Alerts > Alert Collectors*. **2.** Click *Create New*. The *Add New Alert Collector* pane displays. **3.** Configure the following options:

| **Option** | **Description** |
|---|---|
| **Name** | Enter a name for the alert collector. |
| **Description** | Enter a description for the alert collector (optional). |
| **Source** | Select one of the following sources: • *FortiDLP* • *FortiCNAPP* • *Others* |
| **Application** | This option is only available when the *Source* is *Others*. Enter the application that will be used as the source. This will be displayed as the *Device Type*, *Data Source Type*, and *Data* *Source Name* for ingested logs. |
| **Data Type** | Select the data type to be received by the alert collector, such as *Alert*. |
| **Data Format** | Select the data format to be received by the alert collector, such as *JSON*. |
| **Data Mapping** | This option is only available when the *Source* is *Others*. Configure the data mapping for FortiAnalyzer alert fields to related JSON attributes. Add and map FortiAnalyzer alert fields as needed. |
| **Option** | **Description** |
|  | For example, see the *Data Mapping* below. |
| **Token Expired On** | Enter the expiry date for the token. By default, the token expiry is six months after the alert collector is configured. |

<!-- page 363 -->

**4.** Click *Generate Token*. The *Access Token* displays. This token grants access to the FortiAnalyzer. This is the only chance to copy and save the token, so it is important to copy it now before proceeding to configure the webhook in FortiDLP, FortiCNAPP, or the other application. **5.** Copy the access token and proceed to configure the webhook in the related application for the alert collector. See Configuring the webhook on page 364.

Once the alert collector is created, it can be edited, deleted, or cloned from the *Alert Collectors* pane.

**To regenerate an access token:**

**1.** Go to *Incidents & Alerts > Alert Collectors*. **2.** Select the alert collector and click *Regenerate Token*. The *Regenerate Token* pane displays. **3.** Enter the *Token Expiration Date*. **4.** From the *Last Token Time To Live* dropdown, select the amount of time the previous token should remain valid. The *Last Token Time To Live* is how long the previous token remains valid before a new token is generated, but it cannot extend beyond its original expiration time. **5.** Copy the access token and proceed to replace the previous access token in the webhook configuration. See Configuring the webhook on page 364.

**To troubleshoot using the CLI:**

**1.** In the FortiAnalyzer CLI, enter the following command to show how many messages have been forwarded to fortilogd. This includes FEC data and other types as well.

```
diagnose test app oftpd 7
```

<!-- page 364 -->
**2.** In the FortiAnalyzer CLI, enter the following command to show how many FEC messages have been received from oftpd if there is a line starting with FEC.

```
diagnose test app fortilogd 2
```

## Configuring the webhook

Once you have generated the access token for the FortiAnalyzer alert collector, you must configure the webhook in the related application.

This topic includes instructions to configure the webhook URL in FortiDLP and Lacework FortiCNAPP. To configure the webhook URL when the source for the alert collector is *Others*, see documentation for the application that you are using.

When configuring a webhook in FortiDLP or FortiCNAPP, the endpoint URL must use https. Thus, FortiAnalyzer must allow access for https and have a valid certificate to enable the connection.

**To configure the webhook in FortiDLP:**

**1.** In FortiDLP, go to *Admin Setting > Webhooks*. **2.** Click *Create new webhook*. **3.** In the *Name* field, enter a name for the webhook. **4.** In the *URL* field, enter the FortiAnalyzer URL with `/fazfec` added to the end. For example, `https://faz.fortinet.net/fazfec`. **5.** From the *Event Type* dropdown, select *Detection*. **6.** From the *Payload format* dropdown, select *JSON*. **7.** In the *Headers* field, enter the following pattern, replacing `<token>` with the access token for the alert collector:

```
Authorization: FortiAnalyzer <token>
```

**8.** Configure the other options according to your needs and save the webhook.

For more information about configuring webhooks in FortiDLP, see the FortiDLP Administration Guide on the Fortinet Document Library.

<!-- page 365 -->

The alerts can now be viewed in both FortiDLP and the FortiAnalyzer *Alerts*. For example, see the images below.

<!-- page 366 -->

**To configure the webhook in FortiCNAPP:**

**1.** In FortiCNAPP, go to *Settings > Channels > Destinations*. **2.** Add a destination and set the *Webhook URL* as follows, replacing `<token>` with the access token for the alert collector:

```
https://faz.proservlab-cloud.com/fazfec?token=<token>
```

For more information about configuring the webhook URL in FortiCNAPP, see the Lacework FortiCNAPP Administration Guide on the Fortinet Document Library.

## Alert collector logs

Once the alert collector and webhook have been configured, the relevant external alerts can be seen in FortiAnalyzer.

<!-- page 367 -->

These ingested alerts are parsed and normalized using predefined and automatically generated log parsers. They can be viewed in *Log View > Logs > All*.

As seen in the *Log View* image above, all ingested alerts are displayed under the SIEM device, which is an automatically generated per-ADOM singleton device for third-party alerts. An example of the SIEM device is pictured below.

The predefined and automatically generated log parsers for alert collectors can be found in *Incidents & Alerts >* *Log Parsers > Log Parsers* with the category *Fabric Event Collector* (FEC).

| **Log Parser** | **Description** |
|---|---|
| **FortiCNAPP Log Parser** | Automatically available and used to parse logs ingested by the alert collectors with FortiCNAPP as the source. |
| **FortiDLP Log Parser** | Automatically available and used to parse logs ingested by the alert collectors with FortiDLP as the source. |
| **FEC_<alert collector Name>** | Automatically created when an alert collector is configured with *Others* as the source. The log parser is named after the related alert collector and uses the data mapping to parse and normalize the logs. |

<!-- page 368 -->

## Alert collector alerts

To support alert collector configuration, there is a predefined basic alert handler that will generate alerts based on the alerts ingested by the alert collectors. This allows you to view the alerts within *Incidents & Alerts > Alerts* so you can review details and document incident reports conveniently within FortiAnalyzer.

In *Incidents & Alerts > Alert Handlers > Alert Handlers*, the predefined *Ingested External Alerts* is enabled by default to generate alerts using data ingested by the alert collectors.

There is one rule in this alert handlers:

| **Rule** | **Description** |
|---|---|
| **External Alert Ingested Event** | Triggers alerts for external alerts from alert collectors. Alert Severity: Low Log Device Type: Fabric Log Type: Normalized Log Log Field: User Name Log Filter by Text: `data_sourcetags~"ext-alert"` Triggers an alert when a group contains 1 or more log occurences. All logs were generated within a duration of 7 days. Tags: Ext-alert, ${data_sourcename}, ${data_sourcetags} |

Alerts generated by this alert handler can be viewed in *Incidents & Alerts > Alerts > All Alerts*. Enable the *Show* *External* option in the toolbar to display external alerts in the table view.

The following columns in *Alerts* can be used to help you track and review external alerts:

| **Column** | **Description** |
|---|---|
| **Alert Source** | Displays the collector name that ingested the related alert. |
| **Tags** | Displays the custom tags configured in the alert handler rules. |
| **External Alert** | Displays *Yes* when the alert is ingested through an alert collector. |

For more information about using the *Alerts* and creating incidents, see All Alerts on page 242.
