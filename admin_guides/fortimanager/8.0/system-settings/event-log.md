---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "System Settings"
title: "Event Log"
pages: [1234, 1236]
---

# Event Log

<!-- page 1234 -->

The *Event Log* pane provides an audit log of actions made by users on FortiManager. It allows you to view log messages that are stored in memory or on the internal hard disk drive. You can use filters to search the messages and download the messages to the management computer.

See the *FortiManager Log Message Reference*, available from the Fortinet Document Library, for more information about the log messages.

The event log includes logs for modify, request, and response API calls. You can disable or enable JSON API request and response logging in the FortiManager CLI:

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

<!-- page 1235 -->

| **Download** | Download the event logs in either CSV or the normal format to the management computer. |
|---|---|
| **Historical Log** | Click to view the historical logs list. |

| **Back** | Click the back icon to return to the regular view from the historical view. |
|---|---|
| **Delete** | Delete the selected log file. This option is also available from the right-click menu. This option is only available when viewing historical event logs. |
| **View** | View the selected log file. This option is also available from the right-click menu, or by double-clicking on the log file. This option is only available when viewing historical event logs. |
| **Clear** | Clear the selected file of logs. This option is also available from the right- click menu. This option is only available when viewing historical event logs. |
| **Download** | Download the event log. |
| **Type** | Select the type from the dropdown list: • Event Log • FDS Upload Log: Select the device from the dropdown list. • FDS Download Log: Select the service (FDS or FCT) from the *Service* dropdown list, select the event type (*All Event*, *Push Update*, *Poll* *Update*, or *Manual Update*) from the Event dropdown list, and then click *Go* to browse the logs. This option is only available when viewing historical logs. |
| **Search** | Enter a search term to search the historical logs. This option is only available when viewing historical event logs. |

| **Raw Log / Formatted Log** | Click on *Raw Log* to view the logs in their raw state. Click *Formatted Log* to view them in the formatted into a table. |
|---|---|
| **Add Filter** | Filter the event log list based on the log level, user, sub type, or message. See Event log filtering on page 1236. |
| **Pagination** | Browse the pages of logs and adjust the number of logs that are shown per page. |

The following information is shown:

| **#** | The log number. |
|---|---|
| **Date/Time** | The date and time that the log file was generated. |
| **Level** | The severity level of the message. For a description of severity levels, see the Log Message Reference. |
| **User** | The user that the log message relates to. |
| **Sub Type** | The event log subtype. For a description of the subtypes for event logs, see the Log Message Reference. |
| **Description** | A description of the event. |
| **Operation** | The change or operation that triggered the event. |
| **Performed On** | Entity affected by the change or operation. For example, when you log out of the FortiManager GUI, the operation is performed on the local FortiManager GUI. |
| **Changes** | Details of the change. |
| **Message** | Log message details. A *Session ID* is added to each log message. The *username* of the administrator is added to log messages wherever applicable for better traceability. |

<!-- page 1236 -->

**Configure the maximum number of days' logs to retain**

You can configure the maximum number of days to retain logs for using the following CLI command:

```
config system locallog disk setting
    set log-max-days <interger>
```

Set the number of days to keep local logs (0 - 365). Use `0` to disable date-based expiration of logs. For more information, see the FortiManager CLI Reference Guide.

## Event log filtering

The event log can be filtered using the *Add Filter* box in the toolbar.

**To filter event log results using the toolbar:**

**1.** Specify filters in the *Add Filter* box.

- **Filter mode**: Click in the *Add Filter* box, select a filter from the dropdown list, then type a value.

- **Text Mode**: Click the *Switch to Text Mode* icon at the right end of the *Add Filter* box to switch to text mode. In this mode, you can type in the whole search criteria. Click the *Switch to Filter Mode* icon to return to filter mode. **2.** Click *Go* to apply the filter.
