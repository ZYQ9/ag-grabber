---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Incidents & Events"
title: "Event collectors"
pages: [334, 341]
---

# Event collectors

<!-- page 334 -->

FortiAnalyzer includes an HTTP-based event ingestion service called Fabric Event Collector (FEC). This service listens on specified ports, such as 8443, and accepts incoming alerts in JSON format. The events are parsed, normalized, enriched, and then displayed in *Event Monitor* and *Log View*. The system also handles throttling, logging, and supports filtering and suppression. Previously, FortiAnalyzer could not receive or interpret event data directly from FortiDLP, FortiCNAPP, or similar external systems through HTTP POST/webhook.

This feature improves integration between FortiAnalyzer and other security products. It eliminates the need for external log forwarding systems and provides a centralized, real-time view of multi-product alerts. This enhances event response, compliance monitoring, and threat correlation capabilities for customers using multiple products.

The event collectors can be configured and managed in *Incidents & Events > Event Collectors*.

Once the event collector is configured, you will generate an access token that can be configured in the webhook for the related application to grant access to FortiAnalyzer. After the webhook is configured, the event collector will ingest logs that can be viewed in *Log View*. These logs will also be used to generate events that will be visible in the *Event Monitor*.

**To create an event collector:**

**1.** Go to *Incidents & Events > Event Collectors*. **2.** Click *Create New*. The *Add New Event Collector* pane displays.

<!-- page 335 -->

**3.** Configure the following options:

| **Name** | Enter a name for the event collector. |
|---|---|
| **Description** | Enter a description for the event collector (optional). |
| **Source** | Select one of the following sources: • *FortiDLP* • *FortiCNAPP* • *Others* |
| **Application** | This option is only available when the *Source* is *Others*. Enter the application that will be used as the source. This will be displayed as the *Device Type*, *Data Source Type*, and *Data* *Source Name* for ingested logs. |
| **Data Type** | Select the data type to be received by the event collector, such as *Alert*. |
| **Data Format** | Select the data format to be received by the event collector, such as *JSON*. |
| **Data Mapping** | This option is only available when the *Source* is *Others*. Configure the data mapping for FortiAnalyzer event fields to related JSON attributes. Add and map FortiAnalyzer event fields as needed. For example, see the *Data Mapping* below. |
| **Token Expired On** | Enter the expiry date for the token. By default, the token expiry is six months after the event collector is configured. |

**4.** Click *Generate Token*. The *Access Token* displays. This token grants access to the FortiAnalyzer. This is the only chance to copy and save the token, so it is important to copy it now before proceeding to configure the webhook in FortiDLP, FortiCNAPP, or the other application. **5.** Copy the access token and proceed to configure the webhook in the related application for the event collector. See Configuring the webhook on page 336.

Once the event collector is created, it can be edited, deleted, or cloned from the *Event Collectors* pane.

<!-- page 336 -->

**To regenerate an access token:**

**1.** Go to *Incidents & Events > Event Collectors*. **2.** Select the event collector and click *Regenerate Token*. The *Regenerate Token* pane displays. **3.** Enter the *Token Expiration Date*. **4.** From the *Last Token Time To Live* dropdown, select the amount of time the previous token should remain valid. The *Last Token Time To Live* is how long the previous token remains valid before a new token is generated, but it cannot extend beyond its original expiration time. **5.** Copy the access token and proceed to replace the previous access token in the webhook configuration. See Configuring the webhook on page 336.

**To troubleshoot using the CLI:**

**1.** In the FortiAnalyzer CLI, enter the following command to show how many messages have been forwarded to fortilogd. This includes FEC data and other types as well.

```
diagnose test app oftpd 7
```

**2.** In the FortiAnalyzer CLI, enter the following command to show how many FEC messages have been received from oftpd if there is a line starting with FEC.

```
diagnose test app fortilogd 2
```

## Configuring the webhook

Once you have generated the access token for the FortiAnalyzer event collector, you must configure the webhook in the related application.

This topic includes instructions to configure the webhook URL in FortiDLP and Lacework FortiCNAPP. To configure the webhook URL when the source for the event collector is *Others*, see documentation for the application that you are using.

When configuring a webhook in FortiDLP or FortiCNAPP, the endpoint URL must use https. Thus, FortiAnalyzer must allow access for https and have a valid certificate to enable the connection.

**To configure the webhook in FortiDLP:**

**1.** In FortiDLP, go to *Admin Setting > Webhooks*. **2.** Click *Create new webhook*. **3.** In the *Name* field, enter a name for the webhook. **4.** In the *URL* field, enter the FortiAnalyzer URL with `/fazfec` added to the end. For example, `https://faz.fortinet.net/fazfec`. **5.** From the *Event Type* dropdown, select *Detection*. **6.** From the *Payload format* dropdown, select *JSON*.

<!-- page 337 -->

**7.** In the *Headers* field, enter the following pattern, replacing `<token>` with the access token for the event collector:

```
Authorization: FortiAnalyzer <token>
```

**8.** Configure the other options according to your needs and save the webhook.

For more information about configuring webhooks in FortiDLP, see the FortiDLP Administration Guide on the Fortinet Document Library.

The events can now be viewed in both FortiDLP and the FortiAnalyzer *Event Monitor*. For example, see the images below.

<!-- page 338 -->

**To configure the webhook in FortiCNAPP:**

**1.** In FortiCNAPP, go to *Settings > Channels > Destinations*. **2.** Add a destination and set the *Webhook URL* as follows, replacing `<token>` with the access token for the event collector:

```
https://faz.proservlab-cloud.com/fazfec?token=<token>
```

For more information about configuring the webhook URL in FortiCNAPP, see the Lacework FortiCNAPP Administration Guide on the Fortinet Document Library.

## Event collector logs

Once the event collector and webhook have been configured, the relevant external alerts can be seen in FortiAnalyzer.

<!-- page 339 -->

These ingested alerts are parsed and normalized using predefined and automatically generated log parsers. They can be viewed in *Log View > Logs > All*.

As seen in the *Log View* image above, all ingested alerts are displayed under the SIEM device, which is an automatically generated per-ADOM singleton device for third-party events. An example of the SIEM device is pictured below.

The predefined and automatically generated log parsers for event collectors can be found in *Incidents & Events* *> Log Parsers > Log Parsers* with the category *Fabric Event Collector* (FEC).

| **Log Parser** | **Description** |
|---|---|
| **FortiCNAPP Log Parser** | Automatically available and used to parse logs ingested by the event collectors with FortiCNAPP as the source. |
| **FortiDLP Log Parser** | Automatically available and used to parse logs ingested by the event collectors with FortiDLP as the source. |
| **FEC_<event collector Name>** | Automatically created when an event collector is configured with *Others* as the source. The log parser is named after the related event collector and uses the data mapping to parse and normalize the logs. |

<!-- page 340 -->

## Event collector events

To support event collector configuration, there is a predefined basic event handler that will generate events based on the alerts ingested by the event collectors. This allows you to view the events within *Incidents &* *Events > Event Monitor* so you can review details and document incident reports conveniently within FortiAnalyzer.

In *Incidents & Events > Event Handlers > Event Handlers*, the predefined *Default Handler for Ingest External* *Events* is enabled by default to generate events using alerts ingested by the event collectors.

There are three rules in this event handler corresponding to the three source options for event collectors:

| **Rule** | **Description** |
|---|---|
| **FortiDLP Ingested Event** | Triggers events for external alerts from FortiDLP. Event Severity: Low Log Field: Host Name, User Name, Log Unique ID Log Filter by Text: `data_sourcetags~"ext-alert" and data_sourcename="FortiDLP"` Triggers an event when a group contains 1 or more log occurences. All logs were generated within a duration of 1 minute. Tags: FEC, Ext-alert, FortiDLP |
| **FortiCNAPP Ingested Event** | Triggers events for external alerts from FortiCNAPP. Event Severity: Low Log Field: Host Name, User Name, Log Unique ID Log Filter by Text: `data_sourcetags~"ext-alert" and data_sourcename="FortiCNAPP"` Triggers an event when a group contains 1 or more log occurences. All logs were generated within a duration of 1 minute. Tags: FEC, Ext-alert, FortiCNAPP |
| **Default Ingested Event** | Triggers events for external alerts from other applications with event collectors configured in FortiAnalyzer. Event Severity: Low Log Field: Host Name, User Name, Log Unique ID Log Filter by Text: `data_sourcetags~"ext-alert" and data_sourcename!="FortiDLP" and` `data_sourcename!="FortiCNAPP"` Triggers an event when a group contains 1 or more log occurences. All logs were generated within a duration of 1 minute. Tags: FEC, Ext-alert |

<!-- page 341 -->

Events generated by this event handler can be viewed in *Incidents & Events > Event Monitor > All Events*. Enable the *Show External* option in the toolbar to display external events in the table view.

The following columns in *Event Monitor* can be used to help you track and review external events:

| **Column** | **Description** |
|---|---|
| **Event Source** | Displays the collector name that ingested the related event. |
| **Tags** | Displays the tags in the FEC alerts as well as the tags configured in the event handler rules. |
| **Event Details** | Displays *Show Details* when applicable. Click *Show Details* to display the *Event Details* pane. |
| **External Event** | Displays *Yes* when the event is ingested through an event collector. |

For more information about using the Event Monitor and creating incidents, see All Events on page 231.
