---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Log"
title: "Entries"
pages: [547, 548]
---

# Entries

<!-- page 547 -->

After configuring logging, you can view the log entries online or download them.

To view the event logs in the GUI:

1. Go to Log > Entries.

2. From the Subtype dropdown list, select the type of log entries to view. 3. From the Level dropdown list, select the severity of events to view. 4. From the User dropdown list, select which user or process generated the log entry. 5. From the User Interface dropdown list, select the IP network service that applies to the log entry. 6. From the Action dropdown list, select the event to view. 7. From the Status dropdown list, select the event result to view.

<!-- page 548 -->

The MAC event log does not report any MAC changes on the port when 802.1X authentication is enabled.

To view the event logs in the CLI:

```
show log eventfilter
```

To download the log entries:

1. Go to Log > Entries.

2. Click Download All.
