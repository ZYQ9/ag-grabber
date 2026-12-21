---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Interfaces"
pages: [200, 273]
---

# Interfaces

<!-- page 200 -->

Interfaces refer to the layer-2 properties of FortiSwitch ports, including VLAN assignment, port security, and MAC security. Interfaces can be ports or trunks (such as link aggregation groups). To assign VLANs to an interface, see Configuring VLANs on page 372. Other layer-2 features are described in their respective chapters.

Go to Switch > Interfaces to see a list of switch interfaces and to see the type of interface and types of VLANs configured.

Except as mentioned in this manual, do not configure the internal interface.

Hover over the Traffic column to view the incoming and outgoing traffic rates:

<!-- page 201 -->

Starting in FortiSwitchOS 8.0.0, you can edit multiple network interfaces at the same time. If the items have different values, the differences are highlighted in purple. You must select or enter the value to be used for the purple elements. For example, in the following figure, the user wants to edit port9, port10, and port11, but the values for the Native VLAN field, the Allowed VLANs field, and Spanning Tree are different. After these differences are resolved, the changes to the three ports can be saved.

At the bottom of the page is the Average Bandwidth Per Interface chart:

The following topics provide information about interfaces:

- Port security on page 201

- MAC security on page 260

## Port security

To control network access, the FortiSwitch unit supports IEEE 802.1X authentication. A supplicant connected to a port on the switch must be authenticated by a RADIUS server to gain access to the network. The supplicant and the authentication server communicate using the switch using the Extensible Authentication Protocol (EAP). The FortiSwitch unit supports EAP-PEAP, EAP-TTLS, and EAP-TLS. Starting in FortiSwitchOS 7.4.0, EAP-FAST is supported.

<!-- page 202 -->

To use the RADIUS server for authentication, you must configure the server before configuring the users or user groups on the FortiSwitch unit.

The FortiSwitch unit implements MAC-based authentication. The switch saves the MAC address of each supplicantʼs device. The switch provides network access only to devices that have successfully been authenticated.

The maximum number of MAC sessions per port is 20 for all FortiSwitch models. The following table lists the maximum number of MAC sessions per switch for each FortiSwitch model.

| Model | Maximum number of MAC sessions per switch |
|---|---|
| 108 | 80 |
| 110 | 100 |
| 124/224/324/424/624/1024 | 240 |
| 148/248/348/448/648/1048/2048 | 480 |
| 3032 | 320 |

You can enable the MAC Authentication Bypass (MAB) option for devices (such as network printers) that cannot respond to the 802.1X authentication request. With MAB enabled on the port, the system will use the device MAC address as the user name and password for authentication.

Optionally, you can configure a guest VLAN for unauthorized users, a VLAN for users whose authentication was unsuccessful, and a VLAN for users when the authentication server is unavailable.

<!-- page 203 -->

When the authentication server is unavailable after the server timeout period expires:

- You can control how many seconds the authentication server tries to authenticate users for before assigning them to an untagged VLAN:

```
config switch interface
   edit <interface_name>
      config port-security
         set port-security-mode {802.1X | 802.1X-mac-based}
         set authserver-timeout-period <3-15 seconds>
         set authserver-timeout-vlan {enable | disable}
         set authserver-timeout-vlanid <1-4094>
      end
      set security-groups <security-group-name>
   next
end
```

- If you are using 802.1x MAC-based authentication and FortSwitchOS 7.2.7 or later or FortiSwitchOS 7.4.3 or later, you can control how many seconds the authentication server tries to authenticate users for before assigning them to a tagged VLAN. Select `set authserver-timeout-tagged disable` if you do not want users to be assigned to a tagged VLAN when the authentication server times out. Select `set authserver-timeout-tagged lldp-voice` if you want users to be assigned to the VLAN specified in the `set lldp-profile` command (under `config` `switch physical-port`). Select `set authserver-timeout-tagged static` if you want users to be assigned to the VLAN specified in the `set authserver-timeout-tagged-vlanid` command.

```
config switch interface
   edit <interface_name>
      config port-security
         set port-security-mode 802.1X-mac-based
         set authserver-timeout-period <3-15 seconds>
         set authserver-timeout-tagged {disable | lldp-voice | static}
         set authserver-timeout-tagged-vlanid <1-4094>
      end
   set security-groups <security-group-name>
   next
end
```

- You can control how often the server checks if the RADIUS server is available:

```
config user radius
   edit <RADIUS_user_name>
      set link-monitor {enable | disable}
      set link-monitor-interval <5-120 seconds>
   next
end
```

Starting in FortiSwitchOS 7.2.1, you use the CLI to change the priority of MAB authentication and EAP 802.1X authentication.

When you are testing your system configuration for 802.1X authentication, you can use the monitor mode to allow network traffic to flow, even if there are configuration problems or authentication failures.

This section covers the following topics:

- Dynamic VLAN assignment on page 204

- Dynamic access control lists on page 208

- MAC authentication bypass (MAB) on page 212

- Configuring global settings on page 218

- Configuring the 802.1X settings on an interface on page 220

- Viewing the 802.1X details on page 224

- Clearing authorized sessions on page 226

<!-- page 204 -->

- Authenticating users with a RADIUS server on page 227

- Authenticating an admin user with RADIUS on page 236

- RADIUS accounting and FortiGate RADIUS single sign-on on page 238

- RADIUS change of authorization (CoA) on page 240

- Using RadSec on page 244

- Using RadSec with FortiAuthenticator on page 251

- Use cases on page 256

- Detailed deployment notes on page 259

### Dynamic VLAN assignment

You can configure the RADIUS server to return a VLAN in the authentication reply message:

1. On the FortiSwitch unit, select port-based authentication or MAC-based authentication and a security group. 2. On the RADIUS server, configure the attributes.

Using the GUI:

1. Go to Switch > Interfaces. 2. Select a port and then select Edit. 3. Select 802.1X for port-based authentication or select 802.1X-MAC-based for MAC-based authentication.

4. Select one or more security groups. 5. Select OK.

Using the CLI:

To select port-based authentication and the security group on the FortiSwitch unit:

```
config switch interface
   edit <interface_name>
      config port-security
         set port-security-mode 802.1X
      end
      set security-groups <security-group-name>
   end
```

The FortiSwitch unit will change the native VLAN of the port to that of the VLAN from the server.

To select MAC-based authentication and the security group on the FortiSwitch unit:

```
config switch interface
   edit <interface_name>
      config port-security
         set port-security-mode 802.1X-mac-based
      end
      set security-groups <security-group-name>
   end
```

<!-- page 205 -->
Here, the switch assigns the returned VLAN only to this userʼs MAC address. The native VLAN of the port remains unchanged.

Use the following configuration command to view the MAC-based VLAN assignments:

```
diagnose switch vlan assignment mac list [sorted-by-mac | sorted-by-vlan]
```

Configure the following attributes in the RADIUS server:

- Tunnel-Private-Group-Id—VLAN ID or name (10)

- Tunnel-Medium-Type—IEEE-802 (6)

- Tunnel-Type—VLAN (13)

If the Tunnel-Private-Group-Id attribute is set to the VLAN name, the same string must be specified in the `set description` command under the `config switch vlan` command. For example:

```
config switch vlan
   edit 100
      set description "local_vlan"
   next
end
```

Starting in FortiSwitchOS 7.4.3, when the Tunnel-Private-Group-ID attribute has a Tag field, FortiSwitchOS will ignore the Tag field so that the VLAN string is parsed correctly.

### Setting the priority for egress VLAN assignment

Starting in FortiSwitchOS 7.4.2, you can change how FortiSwitchOS searches for VLANs with names (specified in the `set description` command) that match the Egress-VLAN-Name attribute.

Before FortiSwitchOS 7.4.2, if there was more than one VLAN with the same name (specified in the `set description` command), FortiSwitchOS selected the VLAN with the lowest VLAN ID that matched the Egress-VLAN-Name attribute.

In the following example, the Egress-VLAN-Name attribute is set to `testVLAN`, and three VLANs have the same name of `testVLAN`. FortiSwitchOS matches the Egress-VLAN-Name attribute with the VLAN with the lowest ID, VLAN 4.

| VLAN ID | VLAN name |
|---|---|
| 4 | `testVLAN` |
| 5 | `testVLAN` |
| 6 | `testVLAN` |

In FortiSwitchOS 7.4.2, you can assign a priority to each VLAN. If there is more than one VLAN with the same name (specified in the `set description` command), FortiSwitchOS selects the VLAN with the lowest `assignment-priority` value (which is the highest priority) of the VLANs with names (specified in the `set description` command) that match

<!-- page 206 -->

the RADIUS Egress-VLAN-Name attribute. The `assignment-priority` value can be 1-255. By default, the `assignment-priority` is 128. The lowest `assignment-priority` value gets the highest priority.

In the following example, the Egress-VLAN-Name attribute is set to `localVLAN`, and four VLANs have the same name of `localVLAN`. FortiSwitchOS matches the Egress-VLAN-Name attribute with the VLAN with the lowest priority, VLAN 5.

| VLAN ID | VLAN name | VLAN priority |
|---|---|---|
| 4 | `localVLAN` | 50 |
| 5 | `localVLAN` | 25 |
| 6 | `localVLAN` | 75 |
| 7 | `localVLAN` | 100 |

To set the priority for matching VLAN names:

```
config switch vlan
   edit <VLAN_ID>
      set assignment-priority <1-255>
   next
end
```

For example:

```
config switch vlan
   edit 1
      set assignment-priority 200
   next
end
```

### Using forced priority tagging

Starting in FortiSwitchOS 7.4.3, you can use forced priority tagging on the egress ports of supported models. When the `force-egr-prio-tag` command is set on a port, all egress untagged traffic is priority tagged (VLAN ID = 0). By default, the `force-egr-prio-tag` command is disabled.

Refer to the FortiSwitch feature matrix to see which FortiSwitch models support this feature.

To use forced priority tagging:

```
config switch interface
   edit <interface_name>
      set force-egr-prio-tag enable
   next
end
```

<!-- page 207 -->
### Configuring dynamic non-native VLANs

Starting in FortiSwitchOS 7.0.0, you can use the following RADIUS attributes to configure dynamic non-native VLANs:

- Egress-VLANID—Provides the VLAN identifier and controls whether egress packets are tagged (56). To set the VLAN ID value, use 0x31 for a tagged VLAN or 0x32 for an untagged VLAN. For example, to indicate that VLAN 16 is untagged, the Egress-VLANID is 0x32000010 or 838860816.

- Egress-VLAN-Name—Provides the VLAN name and controls whether egress packets are tagged (58). To provide the VLAN name as the VLAN description string defined under the `config switch vlan` command, use ‘1’ for a tagged VLAN or ‘2’ for an untagged VLAN. For example:

- To assign the description “VLAN_8” to VLAN 8, which is tagged, use the following string: “1VLAN_8”

- To assign the description “SALES_1772” to VLAN 1772, which is untagged, use the following string: “2SALES_1772”

- Ingress-Filters—Enables the use of ingress filters (57). The use of ingress filters cannot be disabled.

The VLAN name in the Egress-VLAN-Name attribute must match the string specified in the `set description` command under the `config switch vlan` command. For example:

```
config switch vlan
   edit 100
      set description "local_vlan"
   next
end
```

You can verify your configuration with the `diagnose switch 802-1x status <port_name>` command. In the following example, the lines in boldface show the dynamic non-native VLANs:

```
S448DF3X15000026 # diagnose switch 802-1x status port1
port1 : Mode: port-based (mac-by-pass enable)
       Link: Link up
       Port State: authorized: (  )
       Dynamic Authorized Vlan : 101
       Dynamic Allowed Vlan list: 30-31,40-41
       Dynamic Untagged Vlan list: 40-41
       EAP pass-through : Enable
       EAP egress-frame-tagged : Enable
       EAP auto-untagged-vlans : Enable
       Allow MAC Move : Disable
       Quarantine VLAN (4093) detection : Enable
       Native Vlan : 101
       Allowed Vlan list: 4-7,30-31,40-41,101
       Untagged Vlan list: 40-41
       Guest VLAN :
       Auth-Fail Vlan :
       AuthServer-Timeout Vlan :
       Sessions info:
       00:00:00:01:01:02
                             Type=802.1x,PEAP,state=AUTHENTICATED,etime=0,eap_cnt=11 params:reAuth=3600
```

<!-- page 208 -->
### Dynamic access control lists

Starting in FortiSwitchOS 7.0.2, you can use RADIUS attributes to configure dynamic access control lists (DACLs) on 802.1X ports. DACLs are configured on a switch or saved on a RADIUS server. You can use DACLs to control traffic per user session, per port, or per MAC address for switch ports directly connected to user clients. DACLs apply to hardware only when 802.1X authentication is successful.

You can use DACLs with 802.1X port-based authentication and 802.1X MAC-based authentication. IPv4 is supported, but IPv6 is not supported. You can use DACLs with monitor mode (`open-auth`) and with static ACLs.

DACLs are disabled by default.

The maximum number of ACL entries per port is 45.

Two RADIUS attributes are supported:

- Filter-Id —The Filter-Id attribute defines the name of a access control list (ACL) predefined in FortiSwitchOS. With 802.1X port-based authentication, the DACL applies to the physical interface. With 802.1X MAC-based authentication, the DACL applies to the source MAC address of the authenticated client. If the Filter-Id cannot be found, the entire DACL fails.

- NAS-Filter-Rule—The NAS-Filter-Rule attribute defines the filter rules at the RADIUS server. After authentication, the DACL applies to the port.

- The NAS-Filter-Rule supports a maximum of 253 characters, and you can specify a maximum of 45 entries per authentication session or a maximum of 45 entries per port.

- A filter rule must be contained within a single NAS-Filter-Rule attribute. Splitting a rule into multiple NAS-Filter-Rule attributes is not supported.

- Do not include blank spaces in the NAS-Filter-Rule. Commas and dashes are allowed.

- A syntax error in one NAS-Filter-Rule causes the entire DACL to fail.

- Starting in FortiSwitchOS 7.6.0, change of authorization (CoA) in DACLs is supported. When DACL is not enabled, the CoA request returns a NAK message (“service not available”). When CoA is active, it creates log messages in the syslog for changes of session authorization attributes (LOG_ID_SWITCH_802_1X_COA_ FILTER_AVP_CHANGE).

When DACL is installed by CoA, a later CoA request without a DACL entry will delete the installed one. However, if the DACL is installed by an authentication request, there is no impact.

The following is the Filter-Id format:

```
Filter-Id += "<filter-name>"
```

For example:

```
Filter-Id += "filter-id-service1"
```

Changing the name of Filter-Id after authentication causes errors in the output of the `diagnose switch 802-1x status-dacl` command when the session is using Filter-Id.

The following is the NAS-Filter-Rule format:

```
NAS-Filter-Rule = " <deny|permit> in <ip|ip-protocol-value> from <any|<ip-addr>|ipv4-addr/mask>
      [<tcp/udp-port|tcp/udp min-max port>] to <any|<ip-addr>|ipv4-addr/mask> [<tcp/udp-port|tcp/udp
      min-max port>] [cnt] "
```

<!-- page 209 -->
The following table explains the syntax of the NAS-Filter-Rule:

| Option | Description |
|---|---|
| <deny\|permit> | Select one of the following: • `permit`—Allow packets that match the rule. • `deny`—Drop packets that match the rule. |
| in | The `in` keyword specifies that the ACL applies only to the inbound traffic from the authenticated client. |
| <ip\|ip-protocol-value> | Specify one of the following for the type of traffic to filter: • `ip`—Any protocol will match. • `ip-protocol-value`—IP traffic specified by either a protocol number or by `tcp`, `udp`, `icmp`, or (for IPv4 only) `igmp`. The range of protocol numbers is 0-255. |
| from <any\|<ip-addr>\|ipv4- addr/mask> | Required. Specify one of the following for the authenticated client source: • • `any`—Specifies any IPv4 source address • `<ip-addr>\|ipv4-addr/mask>`—Enter a series of contiguous source addresses or all source addresses in a subnet. The <mask> is the number of leftmost bits in a packetʼs source IPv4 address that must match the corresponding bits in the source IPv4 address. For example, `10.100.24.1/24` will match an inbound traffic from the authenticated client that has a source IPv4 address where the first three octets are 10.100.24. |
| [<tcp/udp-port\|tcp/udp min- max port>] to | Specify the TCP or UDP port or range of ports. Used when the access control entry is intended to filter client TCP or UDP traffic with one or more specific TCP or UDP source port numbers. You can specify a single port or a single port range, such as 10.105.0.1/24 80 or 10.105.0.1/24 80-100. |
| <any\|<ip-addr>\|ipv4- addr/mask> | Specify one of the following: • `any`—Specifies any IPv4 destination address • `<ip-addr>\|ipv4-addr/mask>`—Enter a series of contiguous destination addresses or all destination addresses in a subnet. The <mask> is the number of leftmost bits in a packetʼs destination IPv4 address that must match the corresponding bits in the destination IPv4 address. For example, `10.100.24.1/24` will match an inbound traffic from the authenticated client that has a destination IPv4 address where the first three octets are 10.100.24. |
| Option | Description |
| [<tcp/udp-port\|tcp/udp min- max port>] | Specify the TCP or UDP port or range of ports. Used when the access control entry is intended to filter client TCP or UDP traffic with one or more specific TCP or UDP destination port numbers. You can specify a single port or a single port range, such as 10.105.0.1/24 80 or 10.105.0.1/24 80-100. For example, to deny any UDP traffic from an authenticated client that has a destination address of any address and a UDP destination port of 357-457: `deny in udp from any to any 357-457` |
| [cnt] | Specify the counter for a RADIUS-assigned access control entry. |

<!-- page 210 -->

For example:

- `NAS-Filter-Rule += "permit in 20 from any to any cnt"`

- `NAS-Filter-Rule += "deny in tcp from any to 10.10.10.1 23"`

- `NAS-Filter-Rule += "permit in tcp from any to any 23"`

When you use the NAS-Filter-Rule attribute, follow these guidelines:

- You can use 8 port ranges (source or destination ports) on the FS-148E, FS-148E-POE, and FS-148E-FPOE models.

- You can use 16 port ranges (source or destination ports) on the FS-108F, FS-108F-POE, FS-108F-FPOE, FS-124E, FS-124E-POE, FS-124E-FPOE, FS-124F, FS-124F-POE, FS-124F-FPOE, FS-148F, FS-148F-POE, and FS-148F-FPOE models.

- You can use up to 32 port ranges (source or destination ports) on the FS-1024E, FS-T1024E, FS-T1024F-FPOE, FS-1048E, FS-3032E, FS-424E, FS-424E-POE, FS-424E-FPOE, FS-M426E-FPOE, FS-224D-FPOE, FS-248D, FS-224E, FS-224E-POE, FS-248E-POE, FS-248E-FPOE, FS-424E-Fiber, FS-448E, FS-448E-POE, and FS-448E-FPOE models.

- Port ranges must have the smaller port number as the first number in the range and the larger port number as the second number in the range. For example, you can specify a port range of `8-10` but not `10-8`.

- If you specify a layer-4 port or layer-4 port range (for example, `permit in TCP` `from any to any 100-200 cnt`) when defining the source or destination in a dynamic ACL entry, FortiSwitchOS discards any port configurations made after the layer-4 configuration.

To enable DACL on an interface:

```
config switch interface
   edit <interface_name>
      config port-security
         set port-security-mode {802.1X | 802.1X-mac-based}
         set dacl enable
      end
   next
end
```

For example:

```
config switch interface
   edit port11
      config port-security
         set port-security-mode 802.1X
         set dacl enable
      end
   next
end
```

<!-- page 211 -->
To configure a value for NAS-Filter-Rule or Filter-Id:

```
config switch acl service custom
   edit <ACL_service>
      set comment <string>
      set color <0-32>
      set protocol {ICMP | IP | TCP/UDP/SCTP}
      set protocol-number <IP protocol number>
      set tcp-portrange <port_number>-<port_number>
      set udp-portrange <port_number>-<port_number>
   next
end
```

For example:

```
config switch acl service custom
   edit filter-id-service1
      set comment "filter ID for service 1"
      set udp-portrange 10000-20000
   next
end
```

To create a template for the Filter-Id RADIUS attribute:

```
config switch acl 802-1X
   edit <policy_ID>
      set description <string>
      set filter-id <string>
      config access-list-entry
         edit <ingress_policy_ID>
            set description <string>
            set group <integer>
            config action
              set count {enable | disable}
              set drop {enable | disable}
            end
            config classifier
              set dst-ip-prefix <IP_address_and_netmask>
              set dst-mac <MAC_address>
              set ether-type <integer>
              set service <service_name>
              set src-ip-prefix <IP_address_and netmask>
              set src-mac <MAC_address>
            end
         next
      end
   next
end
```

<!-- page 212 -->
For example:

```
config switch acl 802-1X
   edit 1
      set description "Test Filter-Id"
      set filter-id “Testing”
      config access-list-entry
         edit 1
            set description "Test ACL entry”
            config action
              set count enable
              set drop enable
            end
            config classifier
              set dst-ip-prefix 192.168.0.0 255.255.255.0
              set ether-type 0x0800
              set service "filter-id-service1"
              set src-ip-prefix 192.168.0.0 255.255.255.0
              set src-mac 00:00:00:00:00:00
            end
         next
      end
   next
end
```

To display the status of DACLs on a specified 802.1X port or on all ports:

```
diagnose switch 802-1x status-dacl [<port_name>]
```

To clear the DACLs from a specified interface or from all interfaces:

```
execute 802-1x dacl-clr-stat [<interface_name>]
```

To reinstall the DACLs on a specified interface or on all interfaces:

```
execute 802-1x dacl-reinstall [<interface_name>]
```

### MAC authentication bypass (MAB)

Devices such as network printers, cameras, and sensors might not support 802.1X authentication. If you enable the MAB option on the port, the system will use the device MAC address as the user name and password for authentication.

MAB retries authentication three times before the device is assigned to a guest VLAN for unauthorized users. By default, reauthentication is disabled. Use the following commands if you want to change the default behavior:

```
config switch global
   config port-security
       set mab-reauth enable
   end
```

You must provision the RADIUS server to authenticate the devices that use MAB, either by adding the MAC addresses as regular users or by implementing additional logic to resolve the MAC addresses in a network inventory database.

<!-- page 213 -->

The following flowchart shows the FortiSwitch 802.1X port-based authentication with MAB enabled and with an authentication priority of `auth-priority legacy`:

<!-- page 214 -->

The following flowchart shows the FortiSwitch 802.1X MAC-based authentication with MAB enabled and with an authentication priority of `auth-priority legacy`:

You use the CLI to change the priority of MAB authentication and EAP 802.1X authentication.

NOTE: MAB authentication must be enabled before you can change the priority of MAB authentication and EAP 802.1X authentication.

- Before FortiSwitchOS 7.2.1, the switch tried EAP 802.1X authentication and MAB authentication in the order that they were received with EAP 802.1X authentication having absolute priority. If authentication failed, users were assigned to the `auth-fail-vlanid` VLAN if it had been configured. There was no time delay. Starting in FortiSwitchOS 7.2.1, use the `set auth-priority legacy` command to keep this priority. After an upgrade, `auth-priority` is set to `legacy` by default.

- Starting in FortiSwitchOS 7.2.1, if you want the switch to try EAP 802.1X authentication first and then MAB authentication if EAP 802.1X fails, use the `set auth-priority dot1x-MAB` command. If MAB authentication also fails, users are assigned to the `auth-fail-vlanid` VLAN if it is configured.

<!-- page 215 -->

- Starting in FortiSwitchOS 7.2.1, if you want the switch to try MAB authentication first and then EAP 802.1X authentication if MAB authentication fails, use the `set auth-priority MAB-dot1x` command. If EAP 802.1X authentication also fails, users are assigned to the `auth-fail-vlanid` VLAN if it is configured.

- Starting in FortiSwitchOS 7.2.3, MAB-only authentication is supported. In this mode, the FortiSwitch unit performs MAB authentication without performing EAP authentication. EAP packets are not sent. To enable MAB-only authentication:

```
config switch interface
   edit interface_name
      config port-security
         set port-security-mode {802.1X | 802.1X-mac-based}
         set mac-auth-bypass enable
         set auth-order MAB
      end
   next
end
```

In the following flowchart, the authentication priority is `dot1x-MAB`. If both EAP 802.1X authentication and MAB authentication fail, the user is assigned to the `auth-fail-vlanid` VLAN. If an EAPoL-Start packet is received after MAB authentication, the switch changes to EAP 802.1X authentication.

<!-- page 216 -->

In the following flowchart, the authentication priority is `MAB-dot1x`. If MAB authentication fails, the switch attempts EAP 802.1X authentication. If an EAPoL-Start packet is received after MAB authentication, the switch attempts EAP 802.1X authentication without any time delay or processing impact.

### Configuring how long MAB sessions are kept

Starting in FortiSwitchOS 7.4.1, you can configure in the CLI how long MAC authentication bypass (MAB) sessions are kept:

- In static mode, MAB sessions are kept until the link goes down or the MAB sessions are manually deleted with the CLI. Before FortiSwitchOS 7.4.1, all MAB sessions behaved this way.

Static mode is the default.

- In dynamic mode, MAB sessions are treated the same way as dynamically learned MAC addresses.

In dynamic mode, you specify how long MAB sessions are kept with the `set mac-aging-interval <90-1000000> seconds` command (under `config switch global`). The minimum value is 90 seconds. By default, the `mac-aging-interval` is set to 300 seconds.

Whenever you change the `mac-aging-interval` or `mab-entry-as` setting, all MAB sessions are deleted, but the EAP sessions are unchanged.

This feature is supported on all FortiSwitch models.

To configure how long MAB sessions are kept:

```
config switch global
   config port-security
      set mab-entry-as {dynamic | static}
   end
end
```

<!-- page 217 -->
### Configuring the maximum number of MAB sessions

Starting in FortiSwitchOS 7.6.2, you can limit the number of sessions allowed on a port. Limiting the number of devices or PCs per port helps increase the security of the network. By default, the maximum number of sessions allowed per port is 20, and you can configure a maximum of 2-20 sessions per port.

The following are required to use this feature:

- MAC-based 802.1x authentication (`set port-security-mode 802.1X-mac-based`)

- MAB (`set mac-auth-bypass enable`)

To configure the maximum number of MAB sessions:

```
config switch interface
   edit <port>
      config port-security
         set client-limit <2-20>
         set mac-auth-bypass enable
         set port-security-mode 802.1X-mac-based
      end
      set security-groups <security-group-name>
   end
```

For example:

```
config switch interface
   edit "port1"
      set allowed-vlans 730,4093
      set untagged-vlans 4093
      set security-groups "FACGRP"
      set snmp-index 1
      config port-security
         set auth-fail-vlan disable
         set auth-order MAB-dot1x
         set auth-priority legacy
         set authserver-timeout-period 3
         set authserver-timeout-tagged disable
         set authserver-timeout-vlan disable
         set client-limit 4
         set eap-auto-untagged-vlans enable
         set eap-passthru enable
         set framevid-apply enable
         set guest-auth-delay 30
         set guest-vlan disable
         set mab-eapol-request 3
         set mac-auth-bypass enable
         set open-auth disable
         set port-security-mode 802.1X-mac-based
         set quarantine-vlan enable
         set radius-timeout-overwrite disable
         set auth-fail-vlanid 200
         set authserver-timeout-vlanid 300
         set guest-vlanid 100
      end
   next
end
```

<!-- page 218 -->
### Specifying how RADIUS request attributes are formatted

Starting in FortiSwitchOS 7.4.1, you can specify how the following RADIUS request attributes are formatted when they are sent to the RADIUS server:

- User-Name

You can select a colon, hyphen, or single hyphen to use as a delimiter, or you can select `none` for no delimiter. By default, you can use a hyphen as the delimiter.

- User-Password

You can select a colon, hyphen, or single hyphen to use as a delimiter, or you can select `none` for no delimiter. By default, you can use a hyphen as the delimiter.

- Called-Station-Id

You can select a colon, hyphen, or single hyphen to use as a delimiter, or you can select `none` for no delimiter. By default, you can use a hyphen as the delimiter.

- Calling-Station-Id

You can select a colon, hyphen, or single hyphen to use as a delimiter, or you can select `none` for no delimiter. By default, you can use a hyphen as the delimiter.

The following are examples of MAC addresses with the different delimiters:

- Using a colon as a delimiter: `00:11:22:33:44:55`

- Using a hyphen as a delimiter: `00-11-22-33-44-55`

- Using a single hyphen as a delimiter: `001122-334455`

- Using `none` for no delimiter: `001122334455`

You can also select whether to use lowercase or uppercase letters in MAC addresses. By default, lowercase letters are used.

To specify how RADIUS request attributes are formatted:

```
config switch global
   config port-security
      set mac-called-station-delimiter {colon | hyphen | none | single-hyphen}
      set mac-calling-station-delimiter {colon | hyphen | none | single-hyphen}
      set mac-case {lowercase | uppercase}
      set mac-password-delimiter {colon | hyphen | none | single-hyphen}
      set mac-username-delimiter {colon | hyphen | none | single-hyphen}
   end
```

### Configuring global settings

To select which 802.1X certificate and certificate authority that the FortiSwitch unit uses, see SSL on page 73.

If a link goes down, you can select whether the impacted devices must reauthenticate. If reauthentication is unnecessary, select Do Not Require Re-Authentication. To revert all devices to the unauthenticated state and force each device to reauthenticate, select Require Re-Authentication.

<!-- page 219 -->

MAB retries authentication before assigning a device to a guest VLAN for unauthorized users. MAB is disabled by default in the CLI.

The Re-Authentication Period (Minutes) field defines how often the device needs to reauthenticate (that is, if a session remains active beyond this number of minutes, the system requires the device to reauthenticate). Set the value to 0 to disable reauthentication. NOTE: For MAB authentication, the host entry is automatically re-authenticated after the re-authentication period. To clear the host entry, you need to clear the entry manually.

If 802.1X authentication fails, the Maximum Re-Authentication Attempts field caps the number of attempts that the system will initiate. Set the value to 0 to disable the reauthentication attempts.

Using the GUI:

1. Go to Switch > Port Security.

2. Select Require Reauthentication to revert all devices to the unauthenticated state if the link goes down or select Do Not Require Reauthentication if reauthentication is unnecessary if the link goes down. 3. In the Re-Authentication Period (Minutes) field, enter the number of minutes before the system requires the device to reauthenticate. 4. In the Maximum Re-Authentication Attempts field, enter the maximum number of times that the system tries to reauthorize the session. 5. Select Update.

Using the CLI:

```
config switch global
   config port-security
      set link-down-auth {no-action | set-unauth}
      set mab-reauth {enable | disable}
      set max-reauth-attempt <0-15>
      set reauth-period <0-1440>
   end
```

Changes to global settings only take effect when new 802.1X/MAB sessions are created.

<!-- page 220 -->

### Configuring the 802.1X settings on an interface

To see which models support this feature, refer to the FortiSwitch feature matrix.

Starting in FortiSwitchOS 7.0.0, you can use the CLI to allow an 802.1X client to move between ports that are not directly connected to the FortiSwitch unit without having to delete the 802.1X session. For example, you can move an 802.1X client PC that connects through an IP phone to port1 of the FortiSwitch unit to a port of a third-party switch that connects to port2 of the FortiSwitch unit.

This feature is available for 802.1X port-based authentication, 802.1X MAC-based authentication, MAB enabled or disabled, and EAP pass-through mode enabled or disabled.

MAC-move tagged EAP is not supported.

To use this feature, enable `allow-mac-move` on the destination port (port2 in the example). When you are using the MAC move feature with EAP authentication, you can disable `eap-egress-tagged` to force the switch to always use the untagged EAP response.

Starting in FortiSwitchOS 7.2.3, the MAC move command has changed in the CLI:

- For 200 Series, FS-4xxE, FS-1024E, FS-T1024E, FS-T1024F-FPOE, FS-1048E, and FS-3032E: Use the `set` `allow-mac-move-to {enable | disable}` command under `config switch interface`. If you want to move an 802.1X client from interface 1 to interface 2, enable the MAC move command on interface 2.

- For the FS-108F, FS-108F-POE, FS-108F-FPOE, FS-124E, FS-124E-POE, FS-124E-FPOE, FS-148E, and FS-148E-POE models: Use the `set allow-mac-move-from {enable | disable}` command under `config switch` `interface`. If you want to move an 802.1X client from interface 1 to interface 2, enable the MAC move command on interface 1.

- For the FS-124F, FS-124F-POE, FS-124F-FPOE, FS-148F, FS-148F-POE, and FS-148F-FPOE models: Use the `set allow-mac-move {enable | disable}` command under `config switch global`. Instead of configuring the MAC move command on an interface, configure it globally.

- For the FS-624F, FS-624F-FPOE, FS-648F, and FS-648F-FPOE models:

MAC move and VRRP cannot be enabled at the same time.

- For the FSR-108F, FSR-112F-POE, FSR-216F-POE, FS-1xxE, FS-1xxF, FS-110G-FPOE, and FS-124G models:

You cannot disable MAC move (with the `set allow-mac-move disable` command) when the MAC move address in the source is dynamic.

Using the GUI:

1. Go to Switch > Interfaces.

<!-- page 221 -->

2. Select a port and then select Edit.

3. Select 802.1X for port-based authentication or select 802.1X-MAC-based for MAC-based authentication. The Port Security section displays additional options.

<!-- page 222 -->

4. Select MAC Auth Bypass. 5. Select EAP Pass-Through Mode. NOTE: EAP Pass-Through Mode is enabled by default, which is the recommended setting. If the RADIUS authentication server does not support EAP-TLS, the EAP Pass-Through Mode needs to be disabled. 6. Select Frame VLAN Apply to apply the EAP/MAB frame VLAN to the port native VLAN. NOTE: For phone and PC configuration only, clear the checkbox to preserve the native VLAN when the data traffic is expected to be untagged. 7. Select Open Authentication to enable open authentication (monitor mode) on this interface. Use the monitor mode to test your system configuration for 802.1X authentication. You can use monitor mode to test port-based authentication, MAC-based authentication, EAP pass-through mode, and MAC authentication bypass. After you enable monitor mode, the network traffic will continue to flow, even if the users fail authentication.

<!-- page 223 -->

8. Select Guest VLAN if you want to assign a VLAN to unauthorized users. If you select Guest VLAN, enter the guest VLAN identifier in the Guest VLAN ID field and enter the number of seconds for an unauthorized user to have access as a guest before authorization fails in the Guest Auth Delay field. 9. Select Auth Fail VLAN if you want to assign a VLAN to users who attempted to authenticate but failed to provide valid credentials. If you select Auth Fail VLAN, enter the VLAN identifier in the Auth Fail VLAN ID field. 10. If you want to use the RADIUS-provided reauthentication time, select RADUS Session Timeout. 11. If you are using port-based authentication or MAC-based authentication, select one or more security groups. 12. Select Update.

Using the CLI (for 200 Series, FS-4xxE, FS-1024E, FS-T1024E, FS-T1024F-FPOE, FS-1048E, and FS-3032E):

```
config switch interface
   edit <port>
      config port-security
         set allow-mac-move-to {disable | enable}
         set eap-egress-tagged {disable | enable}
         set port-security-mode {none | 802.1X | 802.1X-mac-based}
            set framevid-apply {disable | enable}
            set auth-fail-vlan {enable | disable}
            set auth-fail-vlanid <vlanid>
            set auth-priority {MAB-dot1x | dot1x-MAB | legacy}
            set authserver-timeout-period <3-15>
            set authserver-timeout-vlan {enable | disable}
            set authserver-timeout-vlanid <1-4094>
            set client-limit <2-20>
            set eap-passthru {enable | disable}
            set guest-auth-delay <integer>
            set guest-vlan {enable | disable}
            set guest-vlanid <vlanid>
            set mac-auth-bypass {enable | disable}
            set open-auth {enable | disable}
            set radius-timeout-overwrite {enable | disable}
      end
      set security-groups <security-group-name>
   end
```

Using the CLI (for FS-108F, FS-108F-POE, FS-108F-FPOE, FS-124E, FS-124E-POE, FS-124E-FPOE, FS-148E, and FS-148E-POE):

```
config switch interface
   edit <port>
      config port-security
         set allow-mac-move-from {disable | enable}
         set eap-egress-tagged {disable | enable}
         set port-security-mode {none | 802.1X | 802.1X-mac-based}
            set framevid-apply {disable | enable}
            set auth-fail-vlan {enable | disable}
            set auth-fail-vlanid <vlanid>
            set auth-priority {MAB-dot1x | dot1x-MAB | legacy}
            set authserver-timeout-period <3-15>
            set authserver-timeout-vlan {enable | disable}
            set authserver-timeout-vlanid <1-4094>
            set client-limit <2-20>
            set eap-passthru {enable | disable}
            set guest-auth-delay <integer>
            set guest-vlan {enable | disable}
            set guest-vlanid <vlanid>
            set mac-auth-bypass {enable | disable}
            set open-auth {enable | disable}
            set radius-timeout-overwrite {enable | disable}
      end
      set security-groups <security-group-name>
   end
```

<!-- page 224 -->
Using the CLI (for FS-124F, FS-124F-POE, FS-124F-FPOE, FS-148F, FS-148F-POE, FS-148F-FPOE, FS-6xxF, FSR-1xxF, FSR-216F-POE, FS-110G-FPOE, and FS-124G):

```
config switch global
   config port-security
      set allow-mac-move {disable | enable}
   end
end
config switch interface
   edit <port>
      config port-security
         set eap-egress-tagged {disable | enable}
         set port-security-mode {none | 802.1X | 802.1X-mac-based}
            set framevid-apply {disable | enable}
            set auth-fail-vlan {enable | disable}
            set auth-fail-vlanid <vlanid>
            set auth-priority {MAB-dot1x | dot1x-MAB | legacy}
            set authserver-timeout-period <3-15>
            set authserver-timeout-vlan {enable | disable}
            set authserver-timeout-vlanid <1-4094>
            set client-limit <2-20>
            set eap-passthru {enable | disable}
            set guest-auth-delay <integer>
            set guest-vlan {enable | disable}
            set guest-vlanid <vlanid>
            set mac-auth-bypass {enable | disable}
            set open-auth {enable | disable}
            set radius-timeout-overwrite {enable | disable}
      end
      set security-groups <security-group-name>
   end
```

### Viewing the 802.1X details

You can view the 802.1X details in the GUI and CLI.

Using the GUI:

Go to Switch > Monitor > 802.1x > Interfaces to see which interfaces have been configured for 802.1x authentication.

<!-- page 225 -->

Go to Switch > Monitor > 802.1x > Sessions to see a list of 802.1X MAC authenticated sessions.

Enter a partial or complete MAC address in the Search field to find matching sessions.

Select one or more sessions and click De-Authorize to de-authorize the clients at the selected MAC addresses. You must click De-Authorize in the Confirm De-Authorization dialog before the clients are de-authorized.

Using the CLI:

Use the following command to show diagnostics on one or all ports:

```
diagnose switch 802-1x status [<port>]
```

For example:

```
diagnose switch 802-1x status port3
port3: Mode: mac-based (mac-by-pass enable)
       Link: Link up
       Port State: authorized: ( )
       Dynamic Allowed Vlan list: 101
       Dynamic Untagged Vlan list: 101
       EAP pass-through : Enable
       Auth Order : MAB-dot1x
       Auth Priority : Legacy
       EAP egress-frame-tagged : Enable
       EAP auto-untagged-vlans : Enable
       Allow MAC Move : Disable
       Dynamic Access Control List : Disable
       Quarantine VLAN (4093) detection : Enable
       Native Vlan : 101
       Allowed Vlan list: 1-200
       Untagged Vlan list: 101
       Guest VLAN :
       Auth-Fail Vlan :
       AuthServer-Timeout Vlan :
       Switch sessions 1/240, Local port sessions:1/20
       Client MAC Type Traffic-Vlan Dynamic-Vlan
       f0:4d:a2:be:a3:31 802.1x 101 101
       Sessions info:
       f0:4d:a2:be:a3:31 Type=802.1x,TTLS,state=AUTHENTICATED,etime=0,eap_cnt=9 params:reAuth=60
       user="local-RADIUS",security_grp="radiusgrp",fortinet_grp="Radius_Admins"
```

<!-- page 226 -->
### Clearing authorized sessions

You can clear authorized sessions associated with a specific interface or a specific MAC address. When MAB is enabled, the authorized sessions are removed immediately. For EAP authentication, FortiSwitchOS will try to re-authenticate after clearing authorized sessions.

To use the GUI to clear the authorized sessions associated with an interface:

1. Go to Switch > Interfaces. 2. Select one or more ports that you want to clear the authorization from. 3. Select Clear Auth.

To use the CLI to clear the authorized sessions associated with an interface:

```
execute 802-1x clear interface {internal | <port_name>}
```

For example:

```
execute 802-1x clear interface port3
```

To use the CLI to clear the authorized session associated with a MAC address:

```
execute 802-1x clear mac <MAC_address>
```

<!-- page 227 -->
For example:

```
execute 802-1x clear mac 00:21:cc:d2:76:72
```

### Authenticating users with a RADIUS server

If you do not configure `nas-ip` (or set it to 0.0.0.0) when defining the RADIUS server in the CLI, the Radius-Request does not advertise NAS-IP or Called-Station-ID. In the Accounting-Request, Called-Station-ID uses the MAC address of the client port.

If you set NAS-IP to an IP address other than 0.0.0.0 when defining the RADIUS server in the CLI, the Radius-Request uses that address for both NAS-IP and Called-Station-ID. In the Accounting-Request, Called-Station-ID uses the MAC address of the client port, and NAS-IP uses the IP address that you defined.

Using the GUI:

1. Define the RADIUS server: a. Go to System > Authentication > RADIUS. b. Click Add Server.

c. In the Name field, enter a name for the RADIUS server. d. In the Primary Server Address field, enter the IP address for the RADIUS server. e. In the Primary Server Secret field, enter a password to use as a RADIUS key. f. Select Add.

<!-- page 228 -->

2. Create a user group: a. Go to System > User > Group. b. Select Add Group.

c. In the Name field, enter a name for the user group. d. Select Add Server. e. Select the name of the RADIUS server that you configured in step 1. f. Select Add Group. 3. Configure the port security: a. Go to Switch > Interfaces. b. Select a port and then select Edit. c. Select 802.1X for port-based authentication or select 802.1X-MAC-based for MAC-based authentication.

<!-- page 229 -->

d. Select the user group that you configured in step 2.

e. Select OK.

Using the CLI:

1. Define an IPv4 or IPv6 RADIUS server:

```
config user radius
   edit <name>
      set addr-mode ipv4
      set server <IPv4_address>
      set source-ip <ipv4_address>
      set radius-port <radius_port_num>
      set secret <server_password>
      set auth-type {auto | chap | ms_chap | ms_chap_v2 | pap}
      set nas-ip <IPv4_address>
      set all-usergroup {enable | disable}
      set link-monitor {enable | disable}
      set link-monitor-interval <5-120 seconds>
   end
 end
config user radius
   edit <name>
      set addr-mode ipv6
      set server <IPv6_address>
      set source-ip6 <ipv6_address>
      set radius-port <radius_port_num>
      set secret <server_password>
      set auth-type {auto | chap | ms_chap | ms_chap_v2 | pap}
      set nas-ip6 <IPv6_address>
      set all-usergroup {enable | disable}
      set link-monitor {enable | disable}
      set link-monitor-interval <5-120 seconds>
   end
 end
```

2. Create a user group:

```
config user group
   edit <name>
      set member <list>
      config match
         edit 1
             set group-name <name>
             set server-name <name>
         end
      end
   end
end
```

<!-- page 230 -->
3. Configure the switch interface for port-based or MAC-based 802.1X authentication:

```
config switch interface
   edit <interface>
      config port-security
         set port-security-mode 802.1X
      end
      set security-groups <security-group-name>
   end
end
config switch interface
   edit <interface>
      config port-security
         set port-security-mode 802.1X-mac-based
      end
      set security-groups <security-group-name>
   end
end
```

### Example: RADIUS user group

Using the GUI:

1. Define the RADIUS server: a. Go to System > Authentication > RADIUS. b. Click Add Server. c. In the Name field, enter `FortiAuthenticator`. d. In the Server Address field under Primary Server, enter `10.160.36.190`. e. In the Server Secret field under Primary Server, enter `6rF7O4/Zf3p2TutNyeSjPbQc73QrS21wNDmNXd/rg9k6nTR6yMhBRsJGpArhle6UOCb7b8InM3nrCeuVETr/a02` `LpILmIltBq5sUMCNqbR6zp2fS3r35Eyd3IIrzmve4Vusi52c1MrCqVhzzy2EfxkBrx5FhcRQWxStvnVt4+dzLYb` `HZ`.

<!-- page 231 -->

f. Click Add. 2. Create a user group: a. Go to System > User > Group. b. Click Add Group. c. In the Name field, enter `Radius_group`. d. Click Add Server.

<!-- page 232 -->

e. Select FortiAuthenticator as the authentication server.

f. Click Add. 3. Configure the port security: a. Go to Switch > Interfaces. b. Select the port1 row and then select Edit.

c. In the Allowed VLANs field, enter `1`.

<!-- page 233 -->

d. Select 802.1X.

<!-- page 234 -->

e. Select Radius_group.

<!-- page 235 -->

f. Click Update.

Using the CLI:

1. Define the RADIUS server:

```
config user radius
  edit "FortiAuthenticator"
     set secret ENC
          6rF7O4/Zf3p2TutNyeSjPbQc73QrS21wNDmNXd/rg9k6nTR6yMhBRsJGpArhle6UOCb7b8InM3nrCeu
          VETr/a02LpILmIltBq5sUMCNqbR6zp2fS3r35Eyd3IIrzmve4Vusi52c1MrCqVhzzy2EfxkBrx5FhcR
          QWxStvnVt4+dzLYbHZ
     set server “10.160.36.190”
     set addr-mode ipv4
  next
end
```

2. Create a user group:

```
config user group
   edit "Radius_group"
      set member "FortiAuthenticator"
   end
end
```

3. Configure the port security:

```
config switch interface
   edit "port1"
       set allowed-vlans 1
      config port-security
         set port-security-mode 802.1X
      end
      set security-groups "Radius_group"
   end
end
```

### Example: dynamic VLAN

To assign VLAN dynamically for a port on which a user is authenticated, configure the RADIUS server attributes to return the VLAN ID when the user is authenticated. Assuming that the port security mode is set to 802.1X, the FortiSwitch unit will change the native VLAN of the port to the value returned by the server.

Ensure that the following attributes are configured on the RADIUS server:

- Tunnel-Private-Group-Id <integer or string> (the VLAN ID or VLAN name)

- Tunnel-Medium-Type IEEE-802 (6)

- Tunnel-Type VLAN (13)

If the Tunnel-Private-Group-Id is set to the VLAN name, the same string must be specified in the `set description` command under the `config switch vlan` command.

<!-- page 236 -->

### Authenticating an admin user with RADIUS

If you want to use a RADIUS server to authenticate administrators, you must configure the authentication before you create the administrator accounts. Do the following:

1. Configure the FortiSwitch unit to access the RADIUS server. 2. Configure an administrator to authenticate with a RADIUS server and match the user secret to the RADIUS server entry. 3. Create the RADIUS user group.

Using the GUI:

1. Create a RADIUS system admin group: a. Go to System > Admin > Administrators. b. Click Add Administrator. c. In the Name field, enter `RADIUS_Admins`. d. Select Remote. e. For the user group, select Radius_group. f. Select Wildcard. g. For the admin profile, select super_admin.

h. Click Add. 2. Create a user: a. Go to System > User > Definition. b. Click Add User.

<!-- page 237 -->

c. In the Username field, enter `RADIUS1`. d. Select Password from the Type field. e. In the Password field and Confirm Password field, enter `6rF7O4/Zf3p2TutNyeSjPbQc73QrS21wNDmNXd/rg9k6nTR6yMhBRsJGpArhle6UOCb7b8InM3nrCeuVETr/a02` `LpILmIltBq5sUMCNqbR6zp2fS3r35Eyd3IIrzmve4Vusi52c1MrCqVhzzy2EfxkBrx5FhcRQWxStvnVt4+dzLYb` `HZ`.

f. Click Add. 3. Create a user group: a. Go to System > User > Group. b. Click Add Group. c. In the Name field, enter RADIUS_Admins. d. Select RADIUS1 in the Available Users box and select the right arrow to move it to the Members box.

<!-- page 238 -->

e. Click Add.

Using the CLI:

1. Create a RADIUS system admin group:

```
config system admin
   edit "RADIUS_Admins"
      set remote-auth enable
      set accprofile "super_admin"
      set wildcard enable
      set remote-group "RADIUS_Admins"
   next
 end
```

2. Create a user:

```
config user radius
   edit "RADIUS1"
      set secret ENC
            6rF7O4/Zf3p2TutNyeSjPbQc73QrS21wNDmNXd/rg9k6nTR6yMhBRsJGpArhle6UOCb7b8InM3nrCeuVE
            Tr/a02LpILmIltBq5sUMCNqbR6zp2fS3r35Eyd3IIrzmve4Vusi52c1MrCqVhzzy2EfxkBrx5FhcRQWxS
            tvnVt4+dzLYbHZ
      set addr-mode ipv4
   next
 end
```

3. Create a user group:

```
  config user group
   edit "RADIUS_Admins"
      set member "RADIUS1"
   next
end
```

### RADIUS accounting and FortiGate RADIUS single sign-on

To obtain a valid Framed-IP-Address attribute value, you need to manually configure DHCP snooping in the 802.1X-authenticated ports of your VLAN network for both port and MAC modes.

You can use your FortiSwitch unit for RADIUS single sign-on (RSSO) in two modes:

- Standalone mode

- FortiLink mode (FortiSwitch unit managed by FortiGate unit)

The FortiSwitch unit uses 802.1X-authenticated ports to send five types of RADIUS accounting messages to the RADIUS accounting server to support FortiGate RADIUS single sign-on:

- START—The FortiSwitch unit has been successfully authenticated, and the session has started.

- STOP—The FortiSwitch session has ended.

- INTERIM—Periodic messages sent based on the value set using the `set acct-interim-interval` command.

- ON—The FortiSwitch unit will send this message when the switch is turned on.

- OFF—The FortiSwitch unit will send this message when the switch is shut down.

<!-- page 239 -->

Starting in FortiSwitchOS 6.2.1, RADIUS accounting and CoA now support EAP and MAB 802.1X authentication.

### Configuring the RADIUS accounting server and FortiGate RADIUS single sign-on

Starting in FortiSwitchOS 8.0.2, you can configure a maximum of four RADIUS accounting servers per RADIUS user profile in the FortiSwitchOS CLI. When multiple accounting servers are configured, all accounting servers send and receive the accounting packets.

Use the following commands to set up RADIUS accounting and enable a FortiSwitch unit to receive CoA and disconnect messages from the RADIUS server:

```
config user radius
   edit <RADIUS_server_name>
      set acct-interim-interval <seconds>
      set secret <secret_key>
      set server <domain_ipv4_ipv6>
      set addr-mode {ipv4 | ipv6}
      set source-ip <ipv4_addr>
      set source-ip6 <ipv6_addr>
      config acct-server
         edit <entry_ID>
            set status {enable | disable}
            set server <accounting_server>
            set secret <secret_key>
            set port <port_number>
         next
      end
   next
end
```

| Variable | Description |
|---|---|
| <RADIUS_server_name> | Enter the name of the RADIUS server that will be sending CoA and disconnect messages to the FortiSwitch unit. By default, the messages use port 3799. |
| acct-interim-interval <seconds> | Enter the number of seconds between each interim accounting message sent to the RADIUS server. The value range is 60-86400. The default is 600. |
| addr-mode {ipv4 \| ipv6} | Select whether to connect to the RADIUS server with IPv4 or IPv6. The default is IPv4. |
| secret <secret_key> | Enter the shared secret key for authentication with the RADIUS server. |
| server <domain_ipv4_ipv6> | Enter the domain name, IPv4 address, or IPv6 address for the RADIUS server. There is no default. |
| source-ip <ipv4_addr> | If the `addr-mode` was set to `ipv4`, enter the IPv4 address of the server that will be sending accounting messages. The default is 0.0.0.0. |
| Variable | Description |
| source-ip6 <ipv6_addr> | If the `addr-mode` was set to `ipv6`, enter the IPv6 address of the server that will be sending accounting messages. There is no default. |
| <entry_ID> | Enter the entry identifier. The value range is 0-4,294,967,295; however, you can configure a maximum of four RADIUS accounting servers per RADIUS user profile. |
| status {enable \| disable} | Enable or disable RADIUS accounting. The default is disable. |
| server <accounting_server> | Enter the domain name, IPv4 address, or IPv6 address of the RADIUS server that will be receiving the accounting messages. There is no default value. |
| secret <secret_key> | Enter the shared secret key for the RADIUS accounting server. |
| port <port_number> | Enter the port number for the RADIUS accounting server to receive accounting messages from the FortiSwitch unit. The default is 1813. |

<!-- page 240 -->

### Example: RADIUS accounting and single sign-on

Use the following commands to set up RADIUS accounting:

```
config user radius
   edit "local-RADIUS"
      set server 10.0.23.5
      set addr-mode ipv4
      set secret ENC
           LE8xetYYGiE0bkQpBDdH6acilwkYROCos7XK2q5cNPhu8sUDW9/fvkgE+fVURgZGEzTsndt41gb+K+zV9m+nXCno
           UXqivzQdt1UNlMxgKXADnCpXuiY966aJsYigmW/AZ1IM5kweUxvuHK8eqJkkT0nl64c8DID/LMAcCTx6JMapRCBS
      set auth-type ms_chap_v2
      set acct-interim-interval 1200
      set source-ip 10.105.142.19
      config acct-server
         edit 1
            set status enable
            set server 10.0.23.5
            set secret ENC
                 LE8xetYYGiE0bkQpBDdH6acilwkYROCos7XK2q5cNPhu8sUDW9/fvkgE+fVURgZGEzTsndt41gb+K+zV9m+
                 nXCnoUXqivzQdt1UNlMxgKXADnCpXuiY966aJsYigmW/AZ1IM5kweUxvuHK8eqJkkT0nl64c8DID/LMAcCT
                 x6JMapRCBS
            set port 1813
         next
      end
   next
end
```

### RADIUS change of authorization (CoA)

NOTE: For increased security, each subnet interface that will be receiving CoA requests must be configured with the `set allowaccess radius-acct` command.

NOTE: Starting in FortiSwitchOS 6.2.1, RADIUS accounting and CoA support EAP and MAB 802.1X authentication.

<!-- page 241 -->

The FortiSwitch unit supports two types of RADIUS messages:

- CoA messages to change session authorization attributes (such as data filters and the session-timeout setting) during an active session. To change the session timeout for an authenticated session, the CoA-Request message needs to use the IEEE session-timeout attribute.

- Disconnect messages (DMs) to flush an existing session. For MAC-based authentication, all other sessions are unchanged, and the port stays up. For port-based authentication, only one session is deleted.

RADIUS CoA messages use the following Fortinet proprietary attribute:

```
Fortinet-Host-Port-AVPair 42 string
```

The format of the value is as follows:

| Attribute | Value | Description |
|---|---|---|
| Fortinet-Host-Port-AVPair | action=bounce-port | The FortiSwitch unit disconnects all sessions on a port. The port goes down for 10 seconds and then up again. |
| Fortinet-Host-Port-AVPair | action=disable-port | The FortiSwitch unit disconnects all session on a port. The port goes down until the user resets it. |
| Fortinet-Host-Port-AVPair | action=reauth-port | The FortiSwitch unit forces the reauthentication of the current session. |

In addition, RADIUS CoA uses the following attributes:

| Attribute | Value | Description |
|---|---|---|
| session-timeout | <session_timeout_ value> | The FortiSwitch unit disconnects a session after the specified number of seconds of idleness. This value must be more than 60 seconds. NOTE: To use the session-timeout attribute, you must enable the `set radius-timeoutoverwrite` command first. |
| Tunnel-Private-Group-Id | VLAN ID or name (10) | This attribute requires FortiSwitchOS 6.4.12 or 7.2.2 or higher. |
| Tunnel-Medium-Type | IEEE-802 (6) | This attribute requires FortiSwitchOS 6.4.12 or 7.2.2 or higher. |
| Tunnel-Type | VLAN (13) | This attribute requires FortiSwitchOS 6.4.12 or 7.2.2 or higher. |

The FortiSwitch unit sends the following Error-Cause codes in RADIUS CoA-NAK and Disconnect-NAK messages:

| Error Cause | Error Code | Description |
|---|---|---|
| Unsupported Attribute | 401 | This error is a fatal error, which is sent if a request contains an attribute that is not supported. |
| Error Cause | Error Code | Description |
| NAS Identification Mismatch | 403 | This error is a fatal error, which is sent if one or more NAS- Identifier Attributes do not match the identity of the NAS receiving the request. |
| Invalid Attribute Value | 407 | This error is a fatal error, which is sent if a CoA-Request or Disconnect-Request message contains an attribute with an unsupported value. |
| Session Context Not Found | 503 | This error is a fatal error if the session context identified in the CoA-Request or Disconnect-Request message does not exist on the NAS. |

<!-- page 242 -->

### Configuring CoA and disconnect messages

Use the following commands to enable a FortiSwitch unit to receive CoA and disconnect messages from a RADIUS server:

```
config system interface
   edit "mgmt"
      set ip <address> <netmask>
      set allowaccess <access_types>
      set type physical
   next
config user radius
   edit <RADIUS_server_name>
      set radius-coa {enable | disable}
      set radius-port <port_number>
      set secret <secret_key>
      set server <server_name_ipv4_ipv6>
      set addr-mode {ipv4 | ipv6}
   end
```

| Variable | Description |
|---|---|

> config system interface

| ip <address> <netmask> | Enter the interface IP address and netmask. |
|---|---|
| allowaccess <access_types> | Enter the types of management access permitted on this interface. Valid types are as follows: `http https ping snmp ssh telnet` `radius-acct`. Separate each type with a space. You must include `radius-acct` to receive CoA and disconnect messages. |
| <RADIUS_server_name> | Enter the name of the RADIUS server that will be sending CoA and disconnect messages to the FortiSwitch unit. By default, the messages use port 3799. |

> config user radius

| radius-coa {enable \| disable} | Enable or disable whether the FortiSwitch unit will accept CoA and disconnect messages. The default is disable. |
|---|---|
| radius-port <port_number> | Enter the RADIUS port number. By default, the value is 1812. |
| Variable | Description |
| secret <secret_key> | Enter the shared secret key for authentication with the RADIUS server. |
| server <server_name_ipv4_ ipv6> | Enter the domain name, IPv4 address, or IPv6 address for the RADIUS server. There is no default. |
| addr-mode {ipv4 \| ipv6} | Select whether to connect to the RADIUS server with IPv4 or IPv6. |

<!-- page 243 -->

### Example: RADIUS CoA

The following example enables the FortiSwitch unit to receive CoA and disconnect messages from the specified RADIUS server:

```
config system interface
   edit "mgmt"
      set ip 10.105.4.14 255.255.255.0
      set allowaccess ping https http ssh snmp telnet radius-acct
      set type physical
   next
config user radius
   edit "Radius-188-200"
      set radius-coa enable
      set secret ENC
           +2NyBcp8JF3/OijWl/w5nOC++aDKQPWnlC8Ug2HKwn4RcmhqVYE+q07yI9eSDhtiIw63kR/oMBLGwFQoeZfOQWen
           gIlGTb+YQo/lYJn1V3Nwp9sdkcblfyayfc9gTeqe+mFltKl5IWNI7WRYiJC8sxaF9Iyr2/l4hpCiVUMiPOU6fSrj
      set server "10.105.188.200"
      set addr-mode ipv4
   next
end
```

### Viewing the CoA configuration

Use the following command to check the CoA statistics:

```
# diagnose user radius coa
90075.874 DAS: :radius_das_diag_handler:
RADIUS DAS Server List:
radius2:
Type: RADIUS_8021X, IP: 10.105.252.79,
Last CoA/DM Client IP Addr
                              : 10.105.252.79
Disc Reqs
              : 2
Disc ACKs
              : 1
Disc NAKs
              : 1
CoA
     Reqs
              : 0
CoA
     ACKs
              : 0
CoA
     NAKs
              : 0
radius3:
Type: RADIUS_8021X, IP: 10.105.252.76,
Last CoA/DM Client IP Addr
                              :
Disc Reqs
              : 0
Disc ACKs
              : 0
Disc NAKs
              : 0
CoA
     Reqs
              : 0
CoA
     ACKs
              : 0
CoA
     NAKs
              : 0
```

<!-- page 244 -->
### Using RadSec

Starting in FortiSwitchOS 7.6.4, you can now use the RadSec protocol for authentication, authorization, and accounting (AAA) and RADIUS change of authorization (CoA). RadSec provides encrypted communication to RADIUS servers using the Transport Secure Layer (TLS) with a TCP connection (RFC 6614) and using Datagram Transport Layer Security (DTLS) with a UDP connection (RFC 7360). RadSec is supported with Cisco Identity Services Engine (ISE), Aruba ClearPass, and FreeRADIUS.

The TLS or DTLS tunnel is per port, which means that you can have both types of tunnels at the same time in the system. If you have more than one EAP session on the same port, they share the same tunnel if the sessions are using the same authentication server. The FortiSwitch unit can use TLS, DTLS, and UDP at the same time.

Using RadSec solves the lack of security with the RADIUS protocol. The RADIUS protocol does not encrypt most of the data, except for the user’s password, which is encrypted with the insecure MD5 algorithm. RADIUS also uses the User Datagram Protocol (UDP), which is unreliable.

<!-- page 245 -->

In addition to using TLS or DTLS for security, RadSec requires the following:

- The FortiSwitch unit must have a server-side and a client-side Public Key Infrastructure (PKI) x.509-based digital certificate issued by a trusted Certificate Authority (CA).

- The RadSec server must have a PKI certificate.

- A shared secret must be configured for the RadSec server and client. Be default, the shared secret on the FortiSwitch unit is `radsec`. You might need to change it to match the shared secret on the RadSec server. Cisco ISE uses `radius/dtls` as the shared secret, and Aruba ClearPass uses `radsec` as the shared secret.

You can use the Simple Certificate Enrollment Protocol (SCEP) to obtain the certificates or manually import the CA or client certificate; you can also manually generate a certificate using a CSR. For more information about certificates, see Certificate on page 117. You can automatically enroll and renew your SCEP-based certificates.

This section covers the following topics:

- RadSec over TLS on page 245

- RadSec over DTLS on page 245

- Notes on page 246

- Configuring RadSec on page 246

- Configuration example on page 248

### RadSec over TLS

The Access-Request or Accounting-Request message triggers the tunnel setup. The FortiSwitch unit acts as the client side of the tunnel. The CoA-Request from the authentication server uses the same AAA tunnel.

### RadSec over DTLS

The Access-Request or Accounting-Request triggers the tunnel setup, and the FortiSwitch unit acts as the client. The CoA-Request from the Cisco server triggers another DTLS tunnel, and the FortiSwitch unit acts as the server side.

<!-- page 246 -->

### Notes

- You cannot have more than 256 EAP sessions in one tunnel at the same time.

- For RadSec, there is one tunnel per port, which is shared among all devices using that port.

- You must set the `transport-type` to TLS or DTLS (under the `config user radius` command) to be able to configure RadSec.

### Configuring RadSec

You need to use the CLI to configure RadSec.

1. On the global level, specify the listening port for the TLS or DTLS CoA tunnel. By default, the port is set to 2083. The port number on the FortiSwitch unit must match the port number on the RadSec server.

```
config system global
   set radsec-coa-port <port_number>
end
```

2. Configure RadSec. The configuration is similar to defining an IPv4 RADIUS server, but there are additional RadSec-specific commands.

```
config user radius
   edit <RADIUS_user_name>
      set transport-type {DTLS | TLS}
      set acct-fast-framedip-detect <integer>
      set acct-interim-interval <integer>
      set addr-mode ipv4
      set all-usergroup {enable | disable}
      set auth-type {auto | chap | ms_chap | ms_chap_v2 | pap}
      set frame-mtu-size <integer>
      set link-monitor {enable | disable}
      set link-monitor-interval <5-120>
      set nas-ip <use_ip>
      set radius-coa {enable | disable}
      set radius-port <radius_port_num>
      set secret <server_password>
      set server <domain_ipv4>
      set service-type {administrative | authenticate-only | call-check | callbackadministrative
           | callback-framed | callback-login | callback-nas-prompt | framed | login | nas-
           prompt | outbound}
      set source-ip <ipv4_addr>
      set radsec-cert-cn-dns <CN_SAN>
      set radsec-cert-validate {enable | disable}
      set radsec-client-cert <certificate>
      set radsec-connect-timeout <1-5>
      set radsec-idle-timeout <60-3600>
      set radsec-oper-mode TLS-X.509
      set radsec-port <port_number>
      set radsec-server-ca-cert {CA_Cert_1 | Fortinet_CA | Fortinet_CA_Backup | Fortinet_Sub2001_
           CA | Fortinet_Sub2002_CA}
      set radsec-tls-min-ver {TLSv1 | TLSv1-1 | TLSv1-2 | TLSv1-3
      set radsec-dtls-min-ver {DTLSv1 | DTLSv1-2}
      config acct-server
         edit <accounting_server_ID>
            set status {enable | disable}
            set server <accounting_server>
            set secret <accounting_server_secret>
            set port <accounting_server_port>
         next
      end
   next
end
```

<!-- page 247 -->
| Variable | Description | Default |
|---|---|---|
| radsec-cert-cn-dns <CN_SAN> | If you enable `radsec-cert-validate`, specify the common name (CN)/subject alternative name (SAN) for the RADIUS certificate. | No default |
| radsec-cert-validate {enable \| disable} | Enable or disable certificate validation. | disable |
| radsec-client-cert <certificate> | Select which certificate to use for the FortiSwitch unit. You can use a local certificate, import a certificate manually, or use SCEP to obtain the certificate. | No default |
| radsec-connect- timeout <1-5> | Set how many seconds the RadSec connection is maintained. | 2 |
| radsec-idle-timeout <60-3600> | Set how many seconds the RadSec tunnel is idle. | 3600 |
| radsec-oper-mode TLS-X.509 | RadSec uses TLS X.509 certificates. This value cannot be changed. | TLS-X.509 |
| radsec-port <port_ number> | By default, the RadSec server uses port 2083. The port number on the FortiSwitch unit must match the port number on the RadSec server. | 2083 |
| radsec-server-ca-cert {CA_Cert_1 \| Fortinet_ CA \| Fortinet_CA_ Backup \| Fortinet_ Sub2001_CA \| Fortinet_Sub2002_ CA} | Select which CA (root) certificate to use. You can import a CA certificate or use one of the available CA certificates. | No default |
| Variable | Description | Default |
| radsec-tls-min-ver {TLSv1 \| TLSv1-1 \| TLSv1-2 \| TLSv1-3} | If you are using RadSec over TLS, set the minimum version of the TLS protocol for RadSec to use: • `TLSv1`—The minimum version of TLS that RadSec can use is TLS 1.0. • `TLSv1-1`— The minimum version of TLS that RadSec can use is TLS 1.1. • `TLSv1-2`—The minimum version of TLS that RadSec can use is TLS 1.2. • `TLSv1-3`—The minimum version of TLS that RadSec can use is TLS 1.3. | TLSv1 |
| radsec-dtls-min-ver {DTLSv1 \| DTLSv1-2} | If you are using RadSec over DTLS, set the minimum allowed version of the DTLS protocol to use • `DTLSv1`—The minimum version of DTLS that RadSec can use is DTLS 1.0. • `DTLSv1-2`—The minimum version of DTLS that RadSec can use is DTLS 1.2. | DTLSv1 |
| transport-type {DTLS \| TLS \| UDP} | Select which communication type to use: • `DTLS`—RadSec with UDP over TLS. • `TLS`—RadSec with TCP over TLS. • `UDP`—UDP (no RadSec). | TLS |

<!-- page 248 -->

3. Check the status of all RadSec tunnels:

```
diagnostic switch 802-1x status-radsec
```

4. Check the status of the RadSec tunnel for a specific port:

```
diagnostic switch 802-1x status-radsec <port_name>
```

5. Remove the RadSec tunnel for a specific interface or for all interfaces:

```
execute 802-1x radsec-clr-tunnel interface {<interface_name> | <all>}
```

### Configuration example

In the following example, there are two RadSec tunnels, one to Aruba ClearPass and one to Cisco ISE. The FS-1048G model is connected to three FortiSwitch units, which are connected to two hosts.

<!-- page 249 -->

1. Define the Cisco ISE RadSec server.

```
config user radius
   edit "ISE25217"
      set acct-interim-interval 180
      config acct-server
         edit 1
            set status enable
            set server "10.105.252.17"
            set secret ENC RcEWMCGZPSHjI11e3sXZ4yQjrIIAXaM+JMIThz1J16axIeC6UrvMvLKyGC9+NMLfZ33+
            set port 2083
         next
      end
      set radius-coa enable
      set radius-port 2083
      set radsec-cert-cn-dns "iseeap.fortisw.ad"
      set radsec-cert-validate enable
      set radsec-client-cert "1048G152100t2"
      set radsec-idle-timeout 300
      set radsec-server-ca-cert "CA_Cert_1"
      set secret ENC Nkm6uHzEbtVZCehdb7yLyxd4HIWIEQJJ7CrBzSBusaLKZEPChRw6Ngv3UBfQW8L9Sy0pi
      set server "10.105.252.17"
      set transport-type DTLS
   next
end
```

2. Define the Aruba ClearPass RadSec server.

```
config user radius
   edit "CP25286"
      set acct-interim-interval 180
      config acct-server
         edit 1
            set status enable
            set server "10.105.252.86"
            set secret ENC
                 d2tnOGPOkQGaXmSNqrtUC0M8VueWLXJqr3Cwki484gYQM5uX5bw+04Kff0AQ/tARg5FfcwJ0VJxaXZL
                 eiVVvmq3HsRXOZ8cpFqdj5d5+K+yJVrrBvm8r42wqsR0Rv3koNajHFOGUM+KqD6S1oiN26qtzPJmY7B
                 m1DQM21VX+s8ooUtMq
            set port 2083
         next
      end
      set nas-ip 10.105.152.100
      set radius-coa enable
      set radsec-cert-cn-dns "ClearPass_25286"
      set radsec-cert-validate enable
      set radsec-client-cert "1048G152100t2"
      set radsec-idle-timeout 600
      set radsec-server-ca-cert "CA_Cert_1"
      set secret ENC
           abVXyZz7ISZu0Hjnfu2GLzZeA7r1A8GQneqzZj7vK1AY7i7NttfaPCqw4czerP3u8ZjpUSv/EtTv5c5rvAmf1
           qdgQnXJmjxRxWJ8FK/d/X/fYflIIvPQYYfsoiBWOYfut2Y5nzN09O8v+u/H+y+lk1D641S3ZTtneEN5mgxX1h
           pkn0iv
      set server "10.105.252.86"
      set service-type framed
      set transport-type TLS
   next
```

<!-- page 250 -->
end

3. Create a user group for the Cisco ISE server.

```
config user group
   edit "ISE"
      set member "ISE25217"
   next
end
```

4. Create a user group for the the Aruba ClearPass server.

```
config user group
   edit "CP"
      set member "CP25286"
   next
end
```

5. Configure the switch interface that communicates with the Cisco ISE server:

```
config switch interface
   edit "port1"
      set native-vlan 101
      set stp-state disabled
      set security-groups "ISE"
      set snmp-index 1
      config port-security
         set allow-mac-move-to disable
         set auth-fail-vlan disable
         set authserver-timeout-period 3
         set authserver-timeout-tagged disable
         set authserver-timeout-vlan disable
         set dacl disable
         set eap-auto-untagged-vlans enable
         set eap-egress-tagged enable
         set eap-passthru enable
         set framevid-apply enable
         set guest-auth-delay 5
         set guest-vlan disable
         set mab-eapol-request 3
         set mac-auth-bypass disable
         set open-auth disable
         set port-security-mode 802.1X-mac-based
         set quarantine-vlan enable
         set radius-timeout-overwrite disable
         set auth-fail-vlanid 200
         set authserver-timeout-vlanid 300
         set guest-vlanid 100
      end
   next
end
```

<!-- page 251 -->
6. Configure the switch interface that communicates with the Aruba ClearPass server:

```
config switch interface
   edit "port2"
      set native-vlan 102
      set stp-state disabled
      set security-groups "CP"
      set snmp-index 2
      config port-security
         set allow-mac-move disable
         set auth-fail-vlan disable
         set authserver-timeout-period 3
         set authserver-timeout-tagged disable
         set authserver-timeout-vlan disable
         set client-limit 20
         set dacl disable
         set eap-auto-untagged-vlans enable
         set eap-egress-tagged enable
         set eap-passthru enable
         set framevid-apply enable
         set guest-auth-delay 5
         set guest-vlan disable
         set mab-eapol-request 3
         set mac-auth-bypass disable
         set open-auth disable
         set port-security-mode 802.1X-mac-based
         set quarantine-vlan enable
         set radius-timeout-overwrite disable
         set auth-fail-vlanid 200
         set authserver-timeout-vlanid 300
         set guest-vlanid 100
      end
   next
end
```

### Using RadSec with FortiAuthenticator

Starting in FortiSwitchOS 7.6.4 with FortiAuthenticator 8.0.0, you can now use the RadSec protocol with FortiAuthenticator.

<!-- page 252 -->

RADIUS accounting and CoA with RadSec between FortiAuthenticator and FortiSwitch devices are not supported.

The FortiAuthenticator device is an identity and access management solution that provides user identity services to Fortinet products and third-party devices. It offers a range of features designed to secure your network infrastructure including authentication, MFA, IEEE 802.1X support, user authentication, and certificate management.

For a RadSec configuration example with FortiAuthenticator, see Configuring RADSec between FortiAuthenticator and FortiSwitch.

To use RadSec with FortiAuthenticator:

1. Install the server certificate and root CA certificate in FortiAuthenticator.

a. Go to Certificate Management > Certificate Authorities > Local CAs.

b. Click Create New.

<!-- page 253 -->

c. Fill out the page to create your root CA certificate.

Click Save.

d. Go to Certificate Management > Policies > End Entities > Users.

e. Click Create New.

<!-- page 254 -->

f. Fill out the page to generate a certificate for the FortiSwitch unit.

g. Click Save.

h. Go to Authentication > RADIUS Service > General.

i. In the RADSEC Server Certificate dropdown list, select the certificate.

j. Click OK.

2. Enable RadSec in FortiAuthenticator.

<!-- page 255 -->

a. Go to System > Network > Interfaces.

b. Select port1.

Port1 is the management interface.

c. Click Edit.

d. Under Access Rights, enable RADSEC.

e. Click Save.

3. Define the FortiSwitch device in FortiAuthenticator.

<!-- page 256 -->

a. Go to Authentication > RADIUS Service > Clients.

b. Click Create New.

c. In the Name field, enter a name for the FortiSwitch unit.

d. In the Client address field, enter the IP address of the FortiSwitch unit.

e. In the Secret field, enter the shared secret.

f. Enable Require client to send Message-Authenticator attribute, Accept RADIUS accounting messages for usage enforcement, and Support RADIUS Disconnect messages.

g. Click Save.

### Use cases

Here are three use cases for 802.1X authentication.

### Use case 1

In this use case, a Cisco phone uses MAB and uses LLDP-MED to assign the voice VLAN. A PC behind the Cisco phone uses 802.1X authentication with or without dynamic VLAN assignment.

The following is an example configuration:

```
config switch lldp profile
   edit "lldp-cisco-104"
      set 802.1-tlvs port-vlan-id
      set 802.3-tlvs power-negotiation
         config med-network-policy
            edit "voice"
              set assign-vlan enable
              set status enable
              set vlan 104
            next
         set med-tlvs inventory-management network-policy
      next
   end
config switch physical-port
   edit "port1"
      set lldp-profile "lldp-cisco-104"
   next
end
config switch interface
   edit "port1"
      set native-vlan 20
      set security-groups "CISEGRP"
      set snmp-index 1
         config port-security
            set mac-auth-bypass enable // Required. You need to enable MAB.
            set port-security-mode 802.1X-mac-based // Required
         end
      next
   end
```

<!-- page 257 -->
### Use case 2

In this use case, the Cisco phone uses 802.1X authentication and uses LLDP-MED to assign the voice VLAN. A PC behind the Cisco phone uses 802.1X authentication without dynamic VLAN assignment.

RADIUS dynamic VLAN assignment for the voice VLAN must match the voice VLAN configured in the LLDP-MED profile for Cisco phone 802.1X authentication.

The following is an example configuration:

```
config switch lldp profile
   edit "lldp-cisco-104"
      set 802.1-tlvs port-vlan-id
      set 802.3-tlvs power-negotiation
         config med-network-policy
            edit "voice"
              set assign-vlan enable
              set status enable
              set vlan 104
            next
         set med-tlvs inventory-management network-policy
      next
   end
config switch physical-port
   edit "port1"
      set lldp-profile "lldp-cisco-104"
   next
end
config switch interface
   edit "port1"
      set native-vlan 20
      set security-groups "CISEGRP"
      set snmp-index 1
         config port-security
            set mac-auth-bypass disable // Optional
            set eap-auto-untagged-vlans disable // Required. Needed to allow voice traffic with voice
                 VLAN tag at egress
            set port-security-mode 802.1X-mac-based // Required
         end
      next
   end
```

<!-- page 258 -->
### Use case 3

In this use case, the Cisco phone uses 802.1X authentication and uses LLDP-MED to assign the voice VLAN. The PC behind the Cisco phone uses 802.1X authentication with dynamic VLAN assignment.

RADIUS dynamic VLAN assignment for the voice VLAN has to match the voice VLAN configured in the LLDP-MED profile for Cisco phone 802.1X authentication.

The VLAN ID from the RADIUS dynamic VLAN assignment for the PC has to be added in the untagged VLAN list on the port.

The following is an example configuration:

```
config switch lldp profile
   edit "lldp-cisco-104"
      set 802.1-tlvs port-vlan-id
      set 802.3-tlvs power-negotiation
         config med-network-policy
            edit "voice"
              set assign-vlan enable
              set status enable
              set vlan 104
            next
         set med-tlvs inventory-management network-policy
      next
   end
config switch physical-port
   edit "port1"
      set lldp-profile "lldp-cisco-104"
   next
end
config switch interface
   edit "port1"
      set native-vlan 20
      set allowed-vlans 50 60 70 // Assume that VLANs 50, 60, and 70 are a part of the dynamic VLANs
           configured on RADIUS for PCs in different groups.
      set untagged-vlans 50 60 70
      set security-groups "CISEGRP"
      set snmp-index 1
         config port-security
            set mac-auth-bypass disable // Optional
            set eap-auto-untagged-vlans disable // Required. Needed to allow voice traffic with voice
                 VLAN tag at egress
            set port-security-mode 802.1X-mac-based // Required
         end
      next
   end
```

<!-- page 259 -->
### Detailed deployment notes

- The learning-limit feature (`set learning-limit` under the `config switch interface` command) cannot be used with 802.1X authentication on the same port.

- One accounting server is supported per RADIUS profile. NOTE: One RADIUS profile for more than one accounting servers is NOT supported.

- Using more than one security group (with the `set security-groups` command) per security profile is not supported.

- CoA and single sign-on are supported only by the CLI in this release.

- RADIUS CoA is supported in standalone mode and in non-NAT FortiLink mode.

- The FortiSwitch unit supports using FortiAuthenticator, FortiConnect, Microsoft Network Policy Server (NPS), Aruba ClearPass, and Cisco Identity Services Engine (ISE) as the RADIUS server for CoA and RSSO.

- Each RADIUS CoA server can support only one accounting manager in this release.

- RADIUS accounting/CoA/VLAN-by-name features are supported only with `eap-passthru enable`.

- Fortinet recommends a unique secret key for each accounting server.

- For CoA to correctly function with FortiAuthenticator or FortiConnect, you must include the User-Name attribute (you can optionally include the Framed-IP-Address attribute) or the User-Name and Calling-Station-ID attributes in the CoA request.

- To obtain a valid Framed-IP-Address attribute value, you need to manually configure DHCP snooping in the 802.1X-authenticated ports of your VLAN network for both port and MAC modes.

- Port-based basic statistics for RADIUS accounting messages are supported in the Accounting Stop request.

- By default, the accounting server is disabled. You must enable the accounting server with the `set status enable` command.

- The default port for FortiAuthenticator single sign-on is 1813 for the FortiSwitch unit.

- In MAC-based authentication, the maximum number of client MAC addresses is 20. Each model has its own maximum limit.

- Static MAC addresses and sticky MAC addresses are mechanisms for manual/local authorization; 802.1X is a mechanism for protocol-based authorization. Do not mix them.

You can use static/sticky MAC addresses or 802.1X authentication but not both on the same port at the same time. If you do need to use both, you must ensure that the MAC addresses/devices authorized by 802.1X authentication are not included in the static-mac table.

- Fortinet recommends an 802.1X setup rate of 5 to 10 sessions per second.

- Starting in FortiSwitch 6.2.0, when 802.1X authentication is configured, the EAP pass-through mode (`set eap-passthru`) is enabled by default.

- For information about RADIUS attributes supported by FortiSwitchOS, refer to the “Supported attributes for RADIUS CoA and RSSO” appendix.

<!-- page 260 -->

- The authentication and accounting server configuration must be in the same address mode within the same member. The address mode is either IPv4 or IPv6, no matter what the address mode is in the FQDN or raw IP address. The address mode cannot be mixed.

- When a client is authorized with the RADIUS timeout VLAN enabled, the client is placed in the authorization VLAN. If the RADIUS server becomes unavailable afterward and the reauthentication timer expires for the session, the device keeps the client in the authorization VLAN but the state changes from AUTHENTICATED to SERVER_ TIMEOUT.

- In general for 802.1X deployment, Fortinet suggests disabling STP in the 802.1X security ports. If STP is enabled on the ports, the ports must be assigned to STP instances that belong to a dynamic VLAN, guest VLAN, or auth-fail VLAN; otherwise, the network connectivity fails after the ports are authorized and assigned to a dynamic VLAN, guest VLAN, or auth-fail VLAN.

- EAP-MD5 is not supported.

## MAC security

Media Access Control security (MACsec) secures each switch-to-switch link by encrypting all network traffic within an Ethernet LAN.

You can either use the pre-shared key (PSK) mode or the dynamic connectivity association key (CAK) mode.

For the PSK mode, you specify the CAK and the connectivity association name (CKN) for the PSK in the MACsec profile and then apply the profile to a switch port.

For the dynamic-CAK mode, you use a port access entity (PAE) to allow the interface to act as a supplicant or an authenticator:

- When the interface acts as a supplicant, the PAE requests authentication from the RADIUS server before the interface can be accessed.

- When the interface acts as an authenticator, the PAE enforces the authentication, which is provided by the RADIUS server, before the interface can be accessed.

The RADIUS server generates the master session key (MSK), and the CAK is derived from the MSK. You can use the same MACsec profile for both the supplicant and the authenticator.

<!-- page 261 -->

Starting in FortiSwitchOS 7.4.1, there is flexibility to exclude one or more protocols that will not be secured by the MACsec traffic policy. By default, all protocols are encrypted. You can use the CLI to exclude ARP, 802.1q VLAN, FortiLink, IPv4, IPv6, LACP, LLDP, 802.1ad QinQ, and STP packets.

Starting in FortiSwitchOS 7.6.0, MACsec supports AWS Direct Connect in the CLI.

Starting in FortiSwitchOS 7.6.0, you can use the `set mka-sak-rekey-time` command to set the number of seconds before a new secure association key (SAK) is generated. You can set the timer from 60 to 1,000,000 seconds. Set the command to 0 to disable the timer.

To apply a MACsec profile to a port, you need to specify the port and MACsec profile, set the port security mode to `macsec`, and select the MACsec PAE mode:

- If you want to use the PSK mode, select `none` because you do not need the PAE.

- If you want to use the dynamic-CAK mode, select `supp` to have the PAE request authentication from the RADIUS server before the interface can be accessed or select `auth` to have the PAE enforce authentication before the interface can be accessed.

Fortinet recommends that, if you want to change the MACsec profile and MACsec is up and running, shut down the port first. You do not need to shut down the port during the initial MACsec configuration.

Notes:

- SNMP is not supported.

- The `security-mode` must be set to `macsec` for each interface that you want to apply MACsec to.

- The MACsec profile must be applied at the port level. FortiSwitchOS supports PSK mode and dynamic-CAK mode. Static SAK mode is not supported.

- 

- The FSR-108F, FSR-112F-POE, and FSR-216F-POE models support only the GCM-AES-128 cipher suite.

- The FSR-108F, FSR-112F-POE, and FSR-216F-POE models support only the following default settings: `set` `encrypt-traffic enable`, `set include-macsec-sci enable`, and `set include-mka-icv-ind enable`.

This section covers the following topics:

- Configuring PSK-mode MACsec on page 261

- Configuring dynamic-CAK MACsec on page 265

- Viewing the MACsec details on page 270

- Clearing the MACsec statistics on page 270

- Resetting the MACsec statistics on page 270

- Changing the link status on page 270

- Avoiding traffic oversubscription on page 271

### Configuring PSK-mode MACsec

To configure PSK-mode MACsec:

1. Create the MACsec profile, either in the GUI or CLI. 2. Apply the MACsec profile to a port, either in the GUI or CLI.

<!-- page 262 -->

To create a MACsec profile for PSK mode using the GUI:

1. Go to Switch > MAC Security.

2. Click Add MACsec Profile.

3. In the Name field, enter a name for your MACsec profile.

4. By default, the MACsec profile is enabled. If you want to disable the profile, clear the Enabled checkbox.

5. By default, the MACsec Mode is set to Static CAK.

6. By default, MACsec traffic is encrypted. If you do not want to encrypt the MACsec traffic, clear the Encrypt Traffic checkbox.

7. In the MKA Priority field, enter the MACsec MKA priority.

<!-- page 263 -->

8. In the Confidential Offset dropdown list, select the number of bytes for the MACsec traffic confidentiality offset.

Selecting 0 Bytes means that all of the MACsec traffic is encrypted. Selecting 30 Bytes or 50 Bytes means that the first 30 or 50 bytes of MACsec traffic are not encrypted. If you selected GCM-AES-XPN-128 or GCM-AES-XPN-256 for the cipher suite, you must select 0 Bytes for the confidentiality offset.

9. Select the Replay Protect checkbox if you want to drop packets that arrive out of sequence.

10. If you selected the Replay Protect checkbox, enter the number of packets for the MACsec replay window size in the Replay Window field.

If two packets arrive with the difference between their packet identifiers more then the replay window size, the most recent packet of the two is dropped. Enter 0 to ensure that all packets arrive in order without any repeats.

11. In the Cipher Suite dropdown list, select GCM-AES-128, GCM-AES-256, GCM-AES-XPN-128, or GCM-AES-XPN-256.

12. By default, the MACsec Key Agreement (MKA) integrity check value (ICV) indicator is always included.

13. By default, the MACsec transmit secure channel identifier (SCI) is included. If you do not want the MACsec transmit SCI included, clear the Include MACsec SCI checkbox.

14. By default, the MACsec validation is always strict.

15. If you want to configure the MACsec MKA pre-shared key, click + in the MKA PSK area.

a. Enter a name for the MACsec MKA pre-shared key configuration.

b. Enter a 32-byte or 64-byte hexadecimal string for the CAK.

c. Enter the string of hexadecimal digits for the CKN.

The string can be 2-bytes to 64-bytes long.

d. By default, the AES_128_CMAC algorithm is used for encrypting the pre-shared key.

16. In the Traffic Policies area, enter a name for this MACsec traffic policy.

17. By default, the traffic policy must secure traffic for MACsec, and the status of this MACsec traffic policy is enabled.

18. Click Add.

To create a MACsec profile for PSK mode using the CLI:

```
config switch macsec profile
   edit <MACsec_profile_name>
      set cipher_suite {GCM-AES-128 | GCM-AES-256 | GCM-AES-XPN-128 | GCM-AES-XPN-256}
      set confident-offset {0 | 30 | 50}
      set encrypt-traffic {enable | disable}
      set include-macsec-sci {enable | disable}
      set include-mka-icv-ind enable
      set macsec-mode static-cak
      set macsec-validate strict
      set mka-priority <0-255>
      set mka-sak-rekey-time {0 | 60-1000000}
      set replay-protect {enable | disable}
      set replay-window <0-16777215>
      set status {enable | disable}
      config mka-psk
         edit <pre-shared key name>
            set crypto-alg {AES_128_CMAC | AES_256_CMAC}
            set mka-cak <string>
            set mka-ckn <string>
            set status active
         next
      end
      config traffic-policy
         edit <traffic_policy_name>
            set exclude-protocol {arp | dot1q | fortilink | ipv4 | ipv6 | lacp | lldp | qinq | stp}
            set security-policy must-secure
            set status enable
         next
      end
   next
end
```

<!-- page 264 -->
For example:

```
config switch macsec profile
   edit "staticcak"
      set cipher_suite GCM-AES-128
      set confident-offset 0
      set encrypt-traffic enable
      set include-macsec-sci enable
      set include-mka-icv-ind enable
      set macsec-mode static-cak
      set macsec-validate strict
      set mka-priority 199
      config mka-psk
         edit "2"
            set crypto-alg AES_128_CMAC
            set mka-cak "0123456789ABCDEF0123456789ABCDEE"
            set mka-ckn "6162636465666768696A6B6C6D6E6F707172737475767778797A303132333436"
            set status active
         next
      end
      set replay-protect disable
      set replay-window 32
      set status enable
      config traffic-policy
         edit "2"
            set exclude-protocol stp
            set security-policy must-secure
            set status enable
         next
      end
   next
end
```

To apply a PSK-mode MACsec profile to a port in the GUI:

1. Go to Switch > Physical Ports.

2. Select a port and then click Edit.

3. Under MACsec Profile, click the name of the MACsec profile that you want to apply to this port.

4. Make certain that the MACsec PAE Mode is None.

5. Click Update.

To apply a PSK-mode MACsec profile to a port in the CLI:

```
config switch physical-port
   edit <port_name>
      set security-mode macsec
      set macsec-pae-mode none
      set macsec-profile <MACsec_profile_name>
   next
end
```

<!-- page 265 -->
For example:

```
config switch physical-port
   edit port49
      set security-mode macsec
      set macsec-pae-mode none
      set macsec-profile "macsec_profile1"
   next
end
```

### Configuring dynamic-CAK MACsec

For the dynamic-CAK mode, you need to do the following before creating the MACsec profile:

- Specify the certificate authority (CA) for the MACsec CAK.

This is used in the `set eap-tls-ca-cert <CA_certificate>` command in the MACsec profile.

- Import the client certificate to use for the MACsec CAK.

This is used in the `set eap-tls-cert <client_certificate>` command in the MACsec profile.

- Configure the RADIUS server to use for MACsec CAK.

This is used in the `set eap-tls-radius-server <name_of_RADIUS_server>` command in the MACsec profile.

To specify the CA for the MACsec CAK:

```
config system certificate ca
   edit <CA_name>
   next
end
```

For example:

```
config system certificate ca
   edit "MACsec_CA"
   next
end
```

To import the client certificate to use for the MACsec CAK:

```
 config system certificate local
   edit <certificate_name>
      set password <string>
   next
end
```

For example:

```
config system certificate local
   edit "MACsec_certificate"
      set password ENC
           jVXPqKiU35+clW0peV401S3G3y1wIKPnU0203VPqOou5bZn3uUGem6YUipSHPqME5Lb83KS9n9AmFHhIf6AkZgai
           XBLSWcEczSk95MuZcAl/rS1fl3DIJZ1ev3scj35gANo7bZZq16n+ufqP1QIE2RcUBmqF/ctCdAUxn4BbUthahvj1
   next
end
```

<!-- page 266 -->
To configure the RADIUS server used for MACsec CAK:

```
config user radius
   edit <RADIUS_server_name>
      set secret <server_password>
      set server <domain_ipv4_ipv6>
   next
end
```

For example:

```
config user radius
   edit "radiusserver"
      set secret ENC
           mAKp/cPwUvJktZnfY4aT3Xlz6n+hZEdhO1safouKrY2Vousxu9kGUGx9NEZWargxMQOfkF8GtVqjgrs0pGoS+dHZ
           ohqwK4HDtmHmoC9AYsgen9Vmzp1CI0N/5uMr+jjAHYFPdUdW6VBawCAGUeYtXOFL5l74Y5H+Q6zju3qqhE84DO0k
      set server "10.105.252.125"
   next
end
```

To create a MACsec profile for dynamic-CAK mode using the GUI:

1. Go to Switch > MAC Security.

2. Click Add MACsec Profile.

3. In the Name field, enter a name for your MACsec profile.

4. By default, the MACsec profile is enabled. If you want to disable the profile, clear the Enabled checkbox.

5. In the MACsec Mode dropdown list, select Dynamic CAK.

<!-- page 267 -->

6. By default, MACsec traffic is encrypted. If you do not want to encrypt the MACsec traffic, clear the Encrypt Traffic checkbox.

7. In the MKA Priority field, enter the MACsec MKA priority.

8. In the Confidential Offset dropdown list, select the number of bytes for the MACsec traffic confidentiality offset.

Selecting 0 Bytes means that all of the MACsec traffic is encrypted. Selecting 30 Bytes or 50 Bytes means that the first 30 or 50 bytes of MACsec traffic are not encrypted. If you selected GCM-AES-XPN-128 or GCM-AES-XPN-256 for the cipher suite, you must select 0 Bytes for the confidentiality offset.

9. Select the Replay Protect checkbox if you want to drop packets that arrive out of sequence.

10. If you selected the Replay Protect checkbox, enter the number of packets for the MACsec replay window size in the Replay Window field.

If two packets arrive with the difference between their packet identifiers more then the replay window size, the most recent packet of the two is dropped. Enter 0 to ensure that all packets arrive in order without any repeats.

11. In the Cipher Suite dropdown list, select GCM-AES-128, GCM-AES-256, GCM-AES-XPN-128, or GCM-AES-XPN-256.

12. By default, the MKA ICV indicator is always included.

13. By default, the MACsec transmit SCI is included. If you do not want the MACsec transmit SCI included, clear the Include MACsec SCI checkbox.

14. By default, the MACsec validation is always strict.

15. In the EAP TLS CA Cert dropdown list, select the CA to use for the MACsec CAK.

16. In the EAP TLS Cert dropdown list, select the client certificate that you imported for the MACsec CAK.

17. In the EAP TLS Identity field, enter the name of the client for the MACsec CAK.

18. In the EAP TLS RADIUS Server dropdown list, select the name of the RADIUS server to use for the MACsec CAK.

<!-- page 268 -->

19. In the Traffic Policies area, enter a name for this MACsec traffic policy.

20. By default, the traffic policy must secure traffic for MACsec, and the status of this MACsec traffic policy is enabled.

21. Click Add.

To create a MACsec profile for dynamic-CAK mode using the CLI:

```
config switch macsec profile
   edit <MACsec_profile_name>
      set cipher_suite {GCM-AES-128 | GCM-AES-256 | GCM-AES-XPN-128 | GCM-AES-XPN-256}
      set confident-offset {0 | 30 | 50}
      set eap-tls-ca-cert <CA_certificate>
      set eap-tls-cert <client_certificate>
      set eap-tls-identity <name_of_client>
      set eap-tls-radius-server <name_of_RADIUS_server>
      set encrypt-traffic {enable | disable}
      set include-macsec-sci {enable | disable}
      set include-mka-icv-ind enable
      set macsec-mode dynamic-cak
      set macsec-validate strict
      set mka-priority <0-255>
      set mka-sak-rekey-time {0 | 60-1000000}
      set replay-protect {enable | disable}
      set replay-window <0-16777215>
      set status {enable | disable}
      config traffic-policy
         edit <traffic_policy_name>
            set exclude-protocol {arp | dot1q | fortilink | ipv4 | ipv6 | lacp | lldp | qinq | stp}
            set security-policy must-secure
            set status enable
         next
      end
   next
end
```

For example:

```
config switch macsec profile
   edit "dynamiccak"
      set cipher_suite GCM-AES-128
      set confident-offset 0
      set eap-tls-ca-cert "MACsec_CA"
      set eap-tls-cert "MACsec_certificate"
      set eap-tls-identity "macsecclient"
      set eap-tls-radius-server "radiusserver"
      set encrypt-traffic enable
      set include-macsec-sci enable
      set include-mka-icv-ind enable
      set macsec-mode dynamic-cak
      set macsec-validate strict
      set mka-priority 215
      set replay-protect disable
      set replay-window 32
      set status enable
      config traffic-policy
         edit "trafficpolicy1"
            set exclude-protocol qinq
            set security-policy must-secure
            set status enable
         next
      end
   next
end
```

<!-- page 269 -->
To apply a dynamic-CAK MACsec profile to a port that will act as the PAE supplicant in the GUI:

1. Go to Switch > Physical Ports.

2. Select a port and then click Edit.

3. Under MACsec Profile, click the name of the MACsec profile that you want to apply to this port.

4. For the MACsec PAE Mode, click Supplicant.

5. Click Update.

To apply a dynamic-CAK MACsec profile to a port that will act as the PAE supplicant in the CLI:

```
config switch physical-port
   edit <port_name>
      set security-mode macsec
      set macsec-pae-mode supp
      set macsec-profile <MACsec_profile_name>
   next
end
```

For example:

```
config switch physical-port
   edit "port25"
      set macsec-pae-mode supp
      set macsec-profile "dynamiccak"
      set security-mode macsec
   next
end
```

To apply a dynamic-CAK MACsec profile to a port that will act as the PAE authenticator in the GUI:

1. Go to Switch > Physical Ports.

2. Select a port and then click Edit.

3. Under MACsec Profile, click the name of the MACsec profile that you want to apply to this port.

4. For the MACsec PAE Mode, click Authenticator.

5. Click Update.

To apply a dynamic-CAK MACsec profile to a port that will act as the PAE authenticator in the CLI:

```
config switch physical-port
   edit <port_name>
      set security-mode macsec
      set macsec-pae-mode auth
      set macsec-profile <MACsec_profile_name>
   next
end
```

For example:

```
config switch physical-port
   edit "port25"
      set macsec-pae-mode auth
      set macsec-profile "dynamiccak"
      set security-mode macsec
   next
end
```

<!-- page 270 -->
### Viewing the MACsec details

To view which MACsec profiles are available:

```
show switch macsec profile
```

To view a specific MACsec profile:

```
show switch macsec profile <MACsec_profile_name>
```

To view the MACsec status for a specific port:

```
diagnose switch macsec status <port_name>
```

To view the MACsec traffic statistics for a specific port:

```
diagnose switch macsec statistics <port_name>
```

### Clearing the MACsec statistics

To clear all MACsec statistics on a single port:

```
execute macsec clearstat physical-port <port_name>
```

For example:

```
execute macsec clearstat physical-port port15
```

### Resetting the MACsec statistics

To reset the MACsec session on a single port on the server side or the client side:

```
execute macsec reset physical-port <port_name>
```

For example:

```
execute macsec reset physical-port port15
```

### Changing the link status

This command applies to the dynamic-CAK mode.

<!-- page 271 -->

To change the link status and reset the MACsec session on a single port for both the server side and the client side:

```
execute macsec toggle physical-port <port_name>
```

For example:

```
execute macsec toggle physical-port port5
```

### Avoiding traffic oversubscription

When the amount of traffic being sent on a network link is greater than the linkʼs capacity, packets might be dropped or delayed, and MACsec sessions might be disrupted. In addition, traffic oversubscription can cause dropped MACsec sessions. For example:

- Traffic oversubscription might occur if traffic is sent from a 100G port to a 10G port and the 10G port is connected to the 10G MACsec physical signaling layer.

- A third-party switch port (10G or 100G) is connected to a FortiSwitch port (10G or 100G), which is connected to the MACsec physical signaling layer. The MACsec physical signaling layer adds a 32-byte header to every packet, causing traffic oversubscription and dropped egress packets.

There are three ways to avoid traffic oversubscription:

- Avoiding traffic oversubscription with a QoS egress policy on page 271

- Avoiding traffic oversubscription with network design on page 272

- Avoiding traffic oversubscription with egress traffic shaping on page 272

### Avoiding traffic oversubscription with a QoS egress policy

You can avoid MACsec sessions being dropped by enabling a QoS egress policy. MACsec control packets go to the highest priority queue in the CPU port, which is the queue least likely to be dropped during traffic congestion.

In the following example, the user configures a QoS policy, `qos-strict`, and applies it to port1.

```
config switch qos qos-policy
   edit "qos-strict"
      config cos-queue
      edit “queue-0”
      next
      edit “queue-1”
      next
      edit “queue-2”
      next
      edit “queue-3”
      next
      edit “queue-4”
      next
      edit “queue-5”
      next
      edit “queue-6”
      next
      edit “queue-7”
      next
      end
      set rate-by kps
      set schedule strict
   next
end
config switch interface
   edit port1
      set native-vlan 100
      set stp-state disabled
      set auto-discovery-fortilink enable
      set snmp-index 25
      config port-security
         set allow-mac-move-to disable
         set macsec-pae-mode none
         set macsec-profile "static"
         set port-security-mode macsec
      end
      set qos-policy "qos-strict"
   next
end
```

<!-- page 272 -->
### Avoiding traffic oversubscription with network design

You can design your network to avoid traffic congestion. Because the MACsec physical signaling layer adds a 32-byte header to every packet, you cannot send the full line rate to the FortiSwitch unit.

For example, if you are sending packets from a third-party switch to a FortiSwitch unit:

| Packet size sent by the third-party switch | Maximum percentage of line rate that packets from third-party switch are transmitted | Packets per second (received by the FortiSwitch 100G port) |
|---|---|---|
| 64 bytes | 72% | 107.14 Mbps |
| 128 bytes | 82% | 69.27 Mbps |
| 256 bytes | 89% | 40.31 Mbps |
| 1500 bytes | 97% | 7.98 Mbps |

### Avoiding traffic oversubscription with egress traffic shaping

You can avoid traffic oversubscription by applying egress traffic shaping on the switch chip. Egress traffic shaping drops traffic before the packets reach the MACsec physical signaling layer, which prevents traffic oversubscription.

In the following example, the user sets the maximum traffic rate (`set max-rate 52413793`) for queue 0 in the QoS policy, `qos-shaper`, and then applies the QoS policy to port1. The maximum traffic rate depends on the port rate and packet size. You might need to experiment with different values for the `set max-rate` command to find the best setting for your network.

```
config switch qos qos-policy
   edit "qos-shaper"
      config cos-queue
         edit “queue-0”
         set max-rate 52413793
         next
         edit “queue-1”
         next
         edit “queue-2”
         next
         edit “queue-3”
         next
         edit “queue-4”
         next
         edit “queue-5”
         next
         edit “queue-6”
         next
         edit “queue-7”
         next
      end
      set rate-by kps
      set schedule strict
   next
end
config switch interface
   edit port1
      set native-vlan 100
      set stp-state disabled
      set auto-discovery-fortilink enable
      set snmp-index 25
      config port-security
         set allow-mac-move-to disable
         set macsec-pae-mode none
         set macsec-profile "static"
         set port-security-mode macsec
      end
      set qos-policy "qos-shaper"
   next
end
```

<!-- page 273 -->
