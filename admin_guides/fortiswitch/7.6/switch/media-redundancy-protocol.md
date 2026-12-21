---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Media Redundancy Protocol"
pages: [388, 392]
---

# Media Redundancy Protocol

<!-- page 388 -->

A ring of Ethernet switches can use the Media Redundancy Protocol (MRP) to overcome a failure faster than with STP. An MRP network consists of a ring of switches with one manager switch; the rest of the switches are clients. The MRP ring ports must be physical ports or a single port configured as a static trunk (this requirement supports FortiLink). The MRP ring ports are disabled in STP.

If a ring has more than one switch that can be the manager, MRP selects the switch with the highest priority (numerically lower number) as the automanager. If a ring has more than one switch that can be the manager and the switches have the same priority, MRP selects the switch with the lowest MAC address as the automanager. Each node of the MRP network must be configured as an automanager (manager switch) or a client. The MRP network cannot contain both a manually configured manager and automanager. The MRP automanager and client switches must have matching parameters, such as MRP VLAN and domain identifier, for the MRP ring to function properly.

MRP sends three types of frames through the ring ports:

- MRP_Test frames detect a failure or recovery of a ring port link.

- MRP_LinkChange frames indicate a failure or recovery of a ring port link.

- MRP_TopologyChange frames indicate that the MRP network topology has changed.

<!-- page 389 -->

Starting in FortiSwitchOS 7.6.0, the FortiSwitch unit supports the following:

- Two MRP rings

- One automanager per client

- Ring-check mode

- The media redundancy interconnection manager (MIM) is not supported.

- The media redundancy interconnection client (MIC) is not supported.

Refer to the FortiSwitch feature matrix to see which FortiSwitch models support this feature.

To configure two MRP rings, each ring must have unique values for `domain-id`, `ring-port1`, and `ring-port2`. The `domain-id` must match all of the FortiSwitch units in the MRP ring.

## Configuring an MRP network

Configuring an MRP network requires the following steps:

1. Configure both ring ports with the MRP VLAN as the `allowed-vlans` or `native-vlan`. 2. Use the default MRP profile (`500ms`) or create a custom MRP profile. 3. Configure the settings for the MRP manager. 4. Configure the settings for the MRP client.

The MRP VLAN identifier must be configured as `allowed-vlans` or `native-vlan` on both ring ports. If there is mismatch between the MRP `vlan-id` and the ring-ports VLAN, MRP is disabled. If MRP is disabled because of a mismatch, you need to configure both ring ports for the MRP VLAN, and then you can manually enable the MRP status.

To configure ring-port 1:

```
config switch interface
   edit "<ring_port1>"
      set allowed-vlans <1-4094>
   next
end
```

For example:

```
config switch interface
   edit "port8"
      set allowed-vlans 4094
   next
end
```

To configure ring-port 2:

```
config switch interface
   edit " <ring_port2>"
      set allowed-vlans <1-4094>
   next
end
```

<!-- page 390 -->
For example:

```
config switch interface
   edit "port27"
      set allowed-vlans 4094
   next
end
```

To create a custom MRP profile:

```
config switch mrp profile
   edit <MRP_profile_name>
      set default-test-interval <30-50 ms>
      set short-test-interval <10-30 ms>
      set test-monitoring-count <1-5>
      set topology-change-interval <10-20 ms>
      set topology-change-repeat-count <1-5>
   next
end
```

With a custom profile, some parameters on the lower range, such as `test-monitoring-count` and `default-test-interval`, might make the MRP ring unstable or flapping. Fortinet recommends fine-tuning these parameters in a custom profile to ensure a stable MRP ring.

To configure the settings for the MRP manager:

```
config switch mrp settings
   edit <MRP_ring_ID>
      set status enable
      set role automanager
      set domain-id <32_hexadecimal_digits>
      set domain-name <domain_name>
      set vlan-id <1-4094>
      set priority <0-65535>
      set ring-port1 <port_name>
      set ring-port2 <port_name>
      set profile-name {500ms | <custom_profile_name>}
   next
end
```

For example:

```
config switch mrp settings
   edit 1
      set status enable
      set role automanager
      set domain-id FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF
      set domain-name domain1
      set vlan-id 4094
      set priority 40960
      set ring-port1 port7
      set ring-port2 port8
      set profile-name profile1
   next
end
```

<!-- page 391 -->
To configure the settings for the MRP client:

```
config switch mrp settings
   edit <MRP_ring_ID>
      set status enable
      set role client
      set domain-id <32_hexadecimal_digits>
      set domain-name <domain_name>
      set vlan-id <1-4094>
      set priority <0-65535>
      set ring-port1 <port_name>
      set ring-port2 <port_name>
      set profile-name {500ms | <custom_profile_name>}
   next
end
```

For example, if you are configuring one MRP ring:

```
config switch mrp settings
   edit 1
      set status enable
      set role client
      set domain-id FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF
      set domain-name domain1
      set vlan-id 4094
      set priority <0-65535>
      set ring-port1 port8
      set ring-port2 port27
      set profile-name profile1
   next
end
```

For example, if you are configuring two MRP rings:

```
config switch mrp settings
   edit "1"
      set status disable
      set role client
      set domain-id FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF
      set domain-name "domain1"
      set vlan-id 1
      set priority 40960
      set ring-port1 port7
      set ring-port2 port8
      set profile-name "500ms"
   next
   edit "2"
      set status disable
      set role client
      set domain-id 9F35CD67-25D0-3B4C-1915-F8B549C47899
      set domain-name "domain2"
      set vlan-id 1
      set priority 40960
      set ring-port1 port9
      set ring-port2 port10
      set profile-name "500ms"
   next
end
```

<!-- page 392 -->
## Viewing the MRP configuration

To display the current MRP settings:

```
get switch mrp settings
```

To display the current MRP status:

```
diagnose switch mrp status {1 | 2}
```

To display the statistics for the MRP manager:

```
diagnose switch mrp stats {1 | 2}
```

To delete the statistics for the MRP manager:

```
diagnose switch mrp clear {1 | 2}
```

To see the configuration commands for the specified MRP profile:

```
show switch mrp profile <MRP_profile_name>
```

To see the configuration commands for the MRP settings:

```
show switch mrp settings
```
