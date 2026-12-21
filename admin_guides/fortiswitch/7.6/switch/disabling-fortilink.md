---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Disabling FortiLink"
pages: [139, 140]
---

# Disabling FortiLink

<!-- page 139 -->

You can completely disable FortiLink from the switch using the CLI.

<!-- page 140 -->

To disable FortiLink discovery globally:

```
config switch global
   set auto-fortilink-discovery disable
end
```

To disable inter-switch links (ISLs) globally:

```
config switch global
   set auto-isl disable
end
```

To disable all LLDP-MED functionality:

```
config switch lldp settings
   set status disable
end
```

To disable ISLs on specific ports only:

```
config switch physical-port
   edit <port_name>
      set lldp-profile default // This profile has auto-isl disabled.
   next
end
```
