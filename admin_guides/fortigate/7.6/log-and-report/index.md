---
product: "FortiOS"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/14c24d37-e9b8-11f1-831c-8acd96f18539/FortiOS-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/7.6.9/administration-guide"
chapter: "Log and Report"
title: "Log and Report"
pages: [4600, 4600]
---

# Log and Report

<!-- page 4600 -->

Logging and reporting are useful components to help you understand what is happening on your network, and to inform you about certain network activities, such as the detection of a virus, a visit to an invalid website, an intrusion, a failed log in attempt, and myriad others.

Logging records the traffic that passes through, starts from, or ends on the FortiGate, and records the actions the FortiGate took during the traffic scanning process. After this information is recorded in a log message, it is stored in a log file that is stored on a log device (a central storage location for log messages). FortiGate supports sending all log types to several log devices, including FortiAnalyzer, FortiAnalyzer Cloud, FortiGate Cloud, and syslog servers. Approximately 5% of memory is used for buffering logs sent to FortiAnalyzer. The FortiGate system memory and local disk can also be configured to store logs, so it is also considered a log device. See Log settings and targets on page 4616 for more information.

Reports show the recorded activity in a more readable format. A report gathers all the log information that it needs, then presents it in a graphical format with a customizable design and automatically generated charts showing what is happening on the network. Reports can be generated on FortiGate devices with disk logging and on FortiAnalyzer devices.

FortiView is a more comprehensive network reporting and monitoring tool. It integrates real-time and historical data into a single view in FortiOS. For more information, see FortiView monitors on page 171.

Performance statistics are not logged to disk. Performance statistics can be received by a syslog server or by FortiAnalyzer.

The following topics provide information about logging and reporting:

- Viewing event logs on page 4600

- System Events log page on page 4603

- Security Events log page on page 4608

- Reports page on page 4612

- Log settings and targets on page 4616

- Logging to FortiAnalyzer on page 4622

- Advanced and specialized logging on page 4634

- Sample logs by log type on page 4672

- Troubleshooting on page 4696

## Sections

- [Viewing event logs](viewing-event-logs.md) (p. 4600)
- [System Events log page](system-events-log-page.md) (p. 4603)
- [Security Events log page](security-events-log-page.md) (p. 4608)
- [Reports page](reports-page.md) (p. 4612)
- [Log settings and targets](log-settings-and-targets.md) (p. 4616)
- [Logging to FortiAnalyzer](logging-to-fortianalyzer.md) (p. 4622)
- [Advanced and specialized logging](advanced-and-specialized-logging.md) (p. 4634)
- [Sample logs by log type](sample-logs-by-log-type.md) (p. 4672)
- [Troubleshooting](troubleshooting.md) (p. 4696)
