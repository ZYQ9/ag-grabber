---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Turning off front-panel LEDs"
pages: [144, 144]
---

# Turning off front-panel LEDs

<!-- page 144 -->

Starting in FortiSwitchOS 8.0.0, you can use the CLI to turn off all LEDs on the front panel of certain FortiSwitch units. By default, this option is disabled, and the front-panel LEDs turn on as needed.

To turn off all front-panel LEDs:

```
config system global
   set front-panel-led-off enable
end
```
