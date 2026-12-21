---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "System Settings"
title: "Event Log"
pages: [559, 561]
---

# Event Log

<!-- page 559 -->

The *Event Log* pane provides an audit log of actions made by users on FortiAnalyzer. It allows you to view log messages that are stored in memory or on the internal hard disk drive. You can use filters to search the messages and download the messages to the management computer.

See the *FortiAnalyzer Log Message Reference*, available from the Fortinet Document Library, for more information about the log messages.

The event log includes logs for modify, request, and response API calls. You can disable or enable JSON API request and response logging in the FortiAnalyzer CLI:

```
config system global
   set jsonapi-log {all | disable | request | response}
      all - logging for both jsonapi request & response.
      disable - disable jsonapi logging for both request & response.
      request - logging for jsonapi request only.
      response - logging for jsonapi response only.
```

Go to *System Settings > Event Log* to view the local log list.

The following options are available:

| **Last...** | Select the amount of time to show from the available options, or select a custom time span or any time. |
|---|---|
| **Add Filter** | Filter the event log list based on the log level, user, sub type, or message. See Event log filtering on page 560. |
| **Column Settings** | Select which columns are enabled or disabled in the Event Log table. |
| **Tools** |  |

| **Display Raw /** **Formatted Log** | Click on *Display Raw* to view the logs in their raw state. Click *Formatted Log* to view logs formatted into a table. |
|---|---|
| **Real-time Log /** **Historical Log** | Click to view the real-time or historical logs list. |
| **Download** | Download the event logs in either CSV or the normal format to the management computer. |
| **Case Sensitive** **Search** | Enable or disable case sensitive searching. |

| **Pagination** | Browse the pages of logs and adjust the number of logs that are shown per page. |
|---|---|

<!-- page 560 -->

The following information is shown:

| **#** | The log number. |
|---|---|
| **Date/Time** | The date and time that the log file was generated. |
| **Device ID** | The ID of the related device. |
| **Level** | The severity level of the message. For a description of severity levels, see the Log Message Reference. |
| **User** | The user that the log message relates to. |
| **Sub Type** | The event log subtype. For a description of the subtypes for event logs, see the Log Message Reference. |
| **Description** | A description of the event. |
| **Operation** | The change or operation that triggered the event. |
| **Performed On** | Entity affected by the change or operation. For example, when you log out of the FortiAnalyzer GUI, the operation is performed on the local FortiAnalyzer GUI. |
| **Changes** | Details of the change. |
| **Message** | Log message details. A *Session ID* is added to each log message. The *username* of the administrator is added to log messages wherever applicable for better traceability. |

## Event log filtering

The event log can be filtered using the *Add Filter* box in the toolbar.

<!-- page 561 -->

**To filter event log results using the toolbar:**

**1.** Specify filters in the *Add Filter* box.

- **Filter mode**: Click in the *Add Filter* box, select a filter from the dropdown list, then type a value.

- **Text Mode**: Click the *Switch to Text Mode* icon at the right end of the *Add Filter* box to switch to text mode. In this mode, you can type in the whole search criteria. Click the *Switch to Filter Mode* icon to return to filter mode. Additional search operators such as "And", "Or", and "Not" can be used in event log filtering. Click the help icon next to the filter bar in the GUI for additional information. **2.** Click *Go* to apply the filter.
