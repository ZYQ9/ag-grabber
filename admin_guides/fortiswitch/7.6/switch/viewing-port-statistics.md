---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Viewing port statistics"
pages: [386, 388]
---

# Viewing port statistics

<!-- page 386 -->

Using the GUI:

Go to Switch > Monitor > Port Stats.

<!-- page 387 -->

To clear the statistics on all ports, select Select All and then select Reset Stats.

To clear the statistics on some of the ports, select the ports and then select Reset Stats.

<!-- page 388 -->

You can also view the incoming and outgoing traffic rates by going to the Switch > Physical Ports page:

Using the CLI:

```
diagnose switch physical-ports port-stats list [<list_of_ports>]
```

For example:

```
diagnose switch physical-ports port-stats list 1,3,4-6
```

To clear all hardware counters (except for QoS, SNMP, and web GUI counters) on the specified ports:

```
diagnose switch physical-ports set-counter-zero [<list_of_ports>]
```

To restore hardware counters (except for QoS, SNMP, and web GUI counters) on the specified ports:

```
diagnose switch physical-ports set-counter-revert [<list_of_ports>]
```
