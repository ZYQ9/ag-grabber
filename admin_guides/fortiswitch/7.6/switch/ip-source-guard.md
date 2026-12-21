---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Switch"
title: "IP source guard"
pages: [285, 293]
---

# IP source guard

<!-- page 285 -->

IP source guard protects a network from IPv4 spoofing by only allowing traffic on a port from specific IPv4 addresses. Traffic from other IPv4 addresses is discarded. The discarded addresses are not logged.

IP source guard allows traffic from the following sources:

- Static entries—IP addresses that have been manually associated with MAC addresses.

- Dynamic entries—IP addresses that have been learned through DHCP snooping.

By default, IP source guard is disabled. You must enable it on each port that you want protected. If you enable IP source guard and then disable it, all static and dynamic entries are removed for that interface.

There is a maximum of 2,048 IP source guard entries. When there is a conflict between static entries and dynamic entries, static entries take precedence over dynamic entries.

<!-- page 286 -->

To see which models support this feature, refer to the FortiSwitch feature matrix.

NOTE: IP source guard does not work with VLAN translation.

Configuring IP source guard consists of the following steps:

1. Enabling IP source guard on page 286 2. Configuring IP source-guard static entries on page 286 3. Checking the IP source-guard entries on page 287 4. (Optional) Checking the IP source-guard violation log on page 287

## Enabling IP source guard

You must enable IP source guard before you can configure it.

To enable IP source guard:

```
config switch interface
   edit <port_name>
      set ip-source-guard enable
   end
```

For example:

```
config switch interface
   edit port6
      set ip-source-guard enable
   end
```

To reset IP source-guard violations for a specific switch interface:

```
execute source-guard-violation reset interface <interface_name>
```

## Configuring IP source-guard static entries

After you enable IP source guard, you can configure static entries by binding IPv4 addresses with MAC addresses. For IP source-guard dynamic entries, you need to configure DHCP snooping. See DHCP snooping on page 276.

Using the GUI:

1. Go to Switch > IP Source Guard. 2. Select Configure for the interface that you want to add IP source guard to. 3. In the Description field, add a description of the configuration. 4. Select +. 5. Required. In the Name field, enter a name for the binding entry. 6. Required. In the IP address field, enter the IPv4 address to bind to the MAC address. Masks are not supported.

<!-- page 287 -->

7. Required. In the MAC address field, enter the MAC address to bind to the IPv4 address. 8. Select Configure to save your configuration.

Using the CLI:

```
config switch ip-source-guard
   edit <port_name>
      config binding-entry
         edit <id>
            set ip <xxx.xxx.xxx.xxx>
            set mac <XX:XX:XX:XX:XX:XX>
         next
      end
   next
end
```

For example:

```
config switch ip-source-guard
   edit port4
      config binding-entry
         edit 1
            set ip 172.168.20
            set mac 00:21:cc:d2:76:72
         next
      end
   next
end
```

## Checking the IP source-guard entries

After you configure IP source guard, you can check the database entries. Static entries are manually added by the `config switch ip-source-guard` command. Dynamic entries are added by DHCP snooping.

Using the GUI:

Go to Switch > Monitor > IP Source Guard.

Using the CLI:

```
diagnose switch ip-source-guard hardware entry list
```

## Checking the IP source-guard violation log

If you want to see events that violate the IP source-guard settings, enable the IP source-guard violation log.

The IP source-guard violation log contains a maximum of 128 entries with a maximum of 5 entries per port, even if more violations have occurred. The maximum values cannot be changed.

To enable the IP source-guard violation log:

```
config switch global
   set log-source-guard-violations enable
   set source-guard-violation-timer <1-1500 minutes>
end
```

<!-- page 288 -->
To display all IP source-guard violations:

```
get switch ip-source-guard-violations all
```

To display IP source-guard violations for a specific switch interface:

```
get switch ip-source-guard-violations interface <interface_name>
```

To reset all IP source-guard violations:

```
execute source-guard-violation reset all
```

To reset IP source-guard violations for a specific switch interface:

```
execute source-guard-violation reset interface <interface_name>
```

## Dynamic ARP inspection

Dynamic ARP Inspection (DAI) prevents man-in-the-middle attacks and IP address spoofing by checking that packets from untrusted ports have valid IP-MAC-address binding. To use DAI, you must first enable the DHCP snooping feature and then enable DAI for each VLAN. See DHCP snooping on page 276.

### Configuring DAI

Configuring DAI consists of the following steps:

1. Enable DAI for each VLAN. By default, it is disabled. 2. Enable DAI for the switch interface. By default, all interfaces are in an untrusted state. You must explicitly configure the trusted interfaces.

### Enable DAI for each VLAN

Using the GUI:

1. Go to Switch > VLAN. 2. Select Add VLAN. 3. Enter the VLAN identifier. 4. Enter a description for the new VLAN. 5. Under DHCP Snooping, select Enable. 6. Select Dynamic ARP Inspection. 7. To save your changes, select Add at the bottom of the page.

Using the CLI:

```
config switch vlan
   edit <vlan-id>
      set arp-inspection {enable | disable}
   next
end
```

<!-- page 289 -->
### Enable DAI for the switch interface

Using the GUI:

1. Go to Switch > Interfaces. 2. Select an interface and click Edit. 3. Enter the VLAN identifier. 4. Enter a description for the new VLAN. 5. Select Untrusted or Trusted for DHCP Snooping. 6. Click Update.

Using the CLI:

```
config switch interface
   edit <interface-name>
      set arp-inspection-trust <untrusted | trusted>
   next
end
```

### Checking ARP packets

Use the following command to see how many ARP packets have been dropped or forwarded:

```
#diagnose switch arp-inspection stats
vlan 100
                   arp-request
                                             arp-reply
-----------------------------------------------------------------------
received
                        0
                                                0
forwarded
                        0
                                                0
dropped
                        0
                                                0
```

## IPv6 router advertisement guard

IPv6-enabled routers send router advertisement (RA) messages to neighboring hosts in the local network. To prevent the spoofing of the RA messages, RA guard inspects RA messages to see if they meet the criteria contained in an RA-guard policy. If the RA messages match the criteria in the policy, they are forwarded. If the RA messages do not match the criteria in the policy, they are dropped.

The IPv6 RA-guard policy checks for the following criteria in each RA message:

- Whether it has been flagged with the M (managed address configuration) flag or O (other configuration) flag

- Whether the hop number is equal or more than the minimum hop limit

- Whether the hop number is equal or less than the maximum hop limit

- Whether the default router preference is set to high, medium, or low

<!-- page 290 -->

- Whether the source IPv6 address matches an allowed address in an IPv6 access list (created with the `config` `router access-list6` command)

- Whether the IPv6 address prefix matches an allowed prefix in an IPv6 prefix list (created with the `config router` `prefix-list6` command)

- Whether the device is a host or a router. If the device is a host, all RA messages are dropped. If the device is a router, the other criteria in the policy are checked.

To see which models support this feature, refer to the FortiSwitch feature matrix.

Configuring IPv6 RA guard consists of the following steps:

1. (Optional) Creating an IPv6 access list on page 290 2. (Optional) Creating an IPv6 prefix list on page 291 3. Creating an IPv6 RA-guard policy on page 291 4. Applying the IPv6 RA-guard policy on page 292 5. (Optional) Viewing available IPv6 RA-guard policies on page 292

### Creating an IPv6 access list

Create an IPv6 access list if you want to specify which source IPv6 address are allowed in RA messages. When no rule in the IPv6 access list is matched, the RA messages are dropped.

To create an IPv6 access list:

```
config router access-list6
   edit <name_of_IPv6_access_list>
      set comments <string>
      config rule
         edit <rule_ID>
            set action {deny | permit}
            set prefix6 {<xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx:xxxx> | any}
            set exact-match {enable | disable}
         next
      end
   end
```

For example:

```
config router access-list6
   edit accesslist1
      set comments "IPv6 access list"
      config rule
         edit 1
            set action permit
            set prefix6 fe80::a5b:eff:fef1:95e5
            set exact-match disable
         next
      end
   end
```

<!-- page 291 -->
### Creating an IPv6 prefix list

Create an IPv6 prefix list if you want to specify which IPv6 prefixes in the RA option type 3 are allowed in RA messages. When no rule in the IPv6 prefix list is matched, the RA messages are dropped.

To create an IPv6 prefix list:

```
config router prefix-list6
   edit <name_of_IPv6_prefix_list>
      set comments <string>
      config rule
         edit <rule_ID>
            set action {deny | permit}
            set prefix6 {<IPv6_prefix> | any}
            set ge <0-128>
            set le <0-128>
         next
      end
   end
```

For example:

```
config router prefix-list6
   edit prefixlist1
      set comments "IPv6 prefix list"
      config rule
         edit 1
            set action permit
            set prefix6 any
            set ge 50
            set le 50
         next
      end
   end
```

### Creating an IPv6 RA-guard policy

In the IPv6 RA-guard policy, you specify the criteria that RA messages must match before the RA messages are forwarded.

To create an IPv6 RA-guard policy:

```
config switch raguard-policy
   edit <RA-guard policy name>
      set device-role {host | router}
      set managed-flag {Off | On}
      set other-flag {Off | On}
      set max-hop-limit <0-255>
      set min-hop-limit <0-255>
      set max-router-preference {high | medium | low}
      set match-src-addr <name_of_IPv6_access_list>
      set match-prefix <name_of_IPv6_prefix_list>
   next
end
```

<!-- page 292 -->
For example:

```
config switch raguard-policy
   edit RApolicy1
      set device-role router
      set managed-flag On
      set other-flag On
      set max-hop-limit 100
      set min-hop-limit 5
      set max-router-preference medium
      set match-src-addr accesslist1
      set match-prefix prefixlist1
   next
end
```

### Applying the IPv6 RA-guard policy

After you create an IPv6 RA-guard policy, you need to apply it to the appropriate switch ports or trunks and VLANs. You can create and apply different policies to different VLANs.

To apply the IPv6 RA-guard policy:

```
config switch interface
   edit <interface_name>
   config raguard
      edit <ID>
         set raguard-policy <name_of_RA_guard_policy>
         set vlan-list <list_of_VLANs>
      next
   end
end
```

For example:

```
config switch interface
   edit <interface_name>
   config raguard
      edit 1
         set raguard-policy RApolicy1
         set vlan-list 1
      next
      edit 2
         set raguard-policy RApolicy2
         set vlan-list 2-5
      next
   end
end
```

### Viewing available IPv6 RA-guard policies

Use the following command to list the available IPv6 RA-guard policies:

```
get switch raguard-policy
```

<!-- page 293 -->
For example:

```
S524DF4K15000024 # get switch raguard-policy
== [ RApolicy1 ]
name: RApolicy1
```
