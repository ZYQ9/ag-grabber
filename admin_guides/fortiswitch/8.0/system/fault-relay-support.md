---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Fault relay support"
pages: [143, 143]
---

# Fault relay support

<!-- page 143 -->

Fault relays are available in FortiSwitch Rugged units: normally closed (NC) and normally open (NO).

“Normally” applies to the condition when the relay is not energized. A normally closed relay opens when energized (the switch is operating properly), and a normally open relay closes. When the FortiSwitch Rugged unit loses power, the NC relay contact changes to a closed state, and the NO relay contact changes to an open state. In addition, the alarm circuit is triggered.

You can change how the ALARM LED functions. Use the following command to have the ALARM LED turn red when only one power supply unit (PSU) is connected:

```
config system global
   set single-psu-fault enable
end
```

By default, the `set single-psu-fault` command is disabled.
