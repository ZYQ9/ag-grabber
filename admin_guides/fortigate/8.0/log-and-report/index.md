---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Log and Report"
title: "Log and Report"
pages: [5369, 5369]
---

# Log and Report

<!-- page 5369 -->

Logging and reporting are useful components to help you understand what is happening on your network, and to inform you about certain network activities, such as the detection of a virus, a visit to an invalid website, an intrusion, a failed log in attempt, and myriad others.

Logging records the traffic that passes through, starts from, or ends on the FortiGate, and records the actions the FortiGate took during the traffic scanning process. After this information is recorded in a log message, it is stored in a log file that is stored on a log device (a central storage location for log messages). FortiGate supports sending all log types to several log devices, including FortiAnalyzer, FortiAnalyzer Cloud, FortiGate Cloud, and syslog servers. Approximately 5% of memory is used for buffering logs sent to FortiAnalyzer. The FortiGate system memory and local disk can also be configured to store logs, so it is also considered a log device. See Log settings and targets on page 5376 for more information.

Reports show the recorded activity in a more readable format. A report gathers all the log information that it needs, then presents it in a graphical format with a customizable design and automatically generated charts showing what is happening on the network. Reports can be generated on FortiGate devices with disk logging and on FortiAnalyzer devices.

FortiView is a more comprehensive network reporting and monitoring tool. It integrates real-time and historical data into a single view in FortiOS. For more information, see FortiView dashboard on page 172.

Performance statistics are not logged to disk. Performance statistics can be received by a syslog server or by FortiAnalyzer.

The following topics provide information about logging and reporting:

- Logging and reporting concepts on page 5369

- Log settings and targets on page 5376

- Log devices on page 5387

- Viewing logs on page 5411

- Reports page on page 5426

- Log fields and log content on page 5429

- Logging specific events and traffic on page 5452

- Sample logs by log type on page 5462

- Troubleshooting on page 5487

## Sections

- [Logging and reporting concepts](logging-and-reporting-concepts.md) (p. 5369)
- [Log settings and targets](log-settings-and-targets.md) (p. 5376)
- [Log devices](log-devices.md) (p. 5387)
- [Viewing logs](viewing-logs.md) (p. 5411)
- [Reports page](reports-page.md) (p. 5426)
- [Log fields and log content](log-fields-and-log-content.md) (p. 5429)
- [Logging specific events and traffic](logging-specific-events-and-traffic.md) (p. 5452)
- [Sample logs by log type](sample-logs-by-log-type.md) (p. 5462)
- [Troubleshooting](troubleshooting.md) (p. 5487)
