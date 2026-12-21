---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Disabling FortiLink"
pages: [146, 147]
---

# Disabling FortiLink

<!-- page 146 -->

You can completely disable FortiLink from the switch using the CLI.

<!-- page 147 -->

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
