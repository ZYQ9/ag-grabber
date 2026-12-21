---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "System"
title: "Using the Reset button on FortiSwitch units"
pages: [143, 144]
---

# Using the Reset button on FortiSwitch units

<!-- page 143 -->

All FortiSwitch units have a Reset button. The Reset button is recessed in a small unlabeled hole in the FortiSwitch faceplate, except for the FS-1048E model, which has the Reset button in back of the switch.

To reset the FortiSwitch unit to the factory default configuration, press the Reset button for about 10 seconds and then release it.

Starting in FortiSwitchOS 7.2.7 and 7.4.3, you can use a CLI command to disable the FortiSwitch hardware Reset button while the OS is running. By default, you can use the FortiSwitch hardware Reset button, even while the OS is running.

To disable the FortiSwitch hardware Reset button while the OS is running:

```
config system global
   set reset-button disable
end
```

To enable the FortiSwitch hardware Reset button:

```
config system global
   set reset-button enable
end
```

<!-- page 144 -->
