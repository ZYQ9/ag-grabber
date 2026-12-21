---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "System"
title: "Fault relay support"
pages: [137, 137]
---

# Fault relay support

<!-- page 137 -->

Fault relays are available in FortiSwitch Rugged units: normally closed (NC) and normally open (NO).

“Normally” applies to the condition when the relay is not energized. A normally closed relay opens when energized (the switch is operating properly), and a normally open relay closes. When the FortiSwitch Rugged unit loses power, the NC relay contact changes to a closed state, and the NO relay contact changes to an open state. In addition, the alarm circuit is triggered.

You can change how the ALARM LED functions. Use the following command to have the ALARM LED turn red when only one power supply unit (PSU) is connected:

```
config system global
   set single-psu-fault enable
end
```

By default, the `set single-psu-fault` command is disabled.
