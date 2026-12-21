---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Switch Controller"
title: "FortiVoice management through FortiGate Voice Controller"
pages: [4140, 4159]
---

# FortiVoice management through FortiGate Voice Controller

<!-- page 4140 -->

The Voice Controller lets FortiGate discover and authorize FortiVoice appliances and FortiFone phones over FortiLink, following the same model as the Switch Controller. Common settings, such as extension numbers, ring groups, and PBX location, can be configured for managed FortiVoice from a single FortiGate, simplifying deployment in FortiGate-centric environments.

## CLI Syntax

A new `config voice-controller managed-voice` command is available to configure FortiVoice devices that are managed by FortiGate:

```
config voice-controller managed-voice
    edit <voice-id>
        config auto-attendant
            Description: Configure auto attendant service.
            edit <name>
                set auto-attendant-name {string}
                set greeting {string}
                set greeting-mode [simple|scheduled]
                set invalid-input-action [dial-extension|dial-operator|...]
                set invalid-input-extension {string}
                config key-action
                    Description: Configuration key actions.
                    edit <name>
                        set action [auto-attendant|call-queue|...]
                        set auto-attendant {string}
                        set call-queue {string}
                        set comments {string}
                        set directory-category [system|business-group|...]
                        set extension {string}
                        set external-number {string}
                        set followed-action [start-over|auto-attendant|...]
                        set prompt-language {string}
                    next
                end
                set max-invalid-input-allowed {integer}
                set max-start-over-times {integer}
                set ring-duration {integer}
                set timeout {integer}
                set timeout-action [call-queue|dial-extension|...]
                set timeout-call-queue {string}
                set timeout-extension {string}
            next
        end
        set description {string}
        config dialplan-quick-setup
            Description: Simplified and brief dialplan for quick setup.
            set announcement {string}
            set auto-attendant {string}
            set emergency-call-trunk {string}
            set incoming-call-action [auto-attendant|dial-local-number|...]
            set local-number {string}
            set outgoing-digits-pattern <outgoing-digits-pattern-name1>, <outgoing-digits-pattern-
name2>, ...
            set status [disable|enable]
            set trunk {string}
        end
        config extension-ring-group
            Description: Configure extension ring-group.
            edit <name>
                set caller-id-option [no-change|prefix|...]
                set display-name {string}
                set external-numbers {string}
                set members <member-name1>, <member-name2>, ...
                set mode [ring-all|ring-sequential]
                set number {string}
                set status [disable|enable]
                set timeout {integer}
            next
        end
        config extension-user
            Description: Configure extension users.
            edit <name>
                set display-name {string}
                set mac-main {mac-address}
                set number {string}
                set sip-password {password}
                set softclient-license {integer}
                set softclient-status [disable|enable]
                set sound-language {string}
                set status [disable|enable]
            next
        end
        set fve-admin [discovered|disable|...]
        set fve-peer {string}
        config pbx-location
            Description: Configure location of PBX.
            set area-code <area-name1>, <area-name2>, ...
            set contact-email {string}
            set contact-phone {string}
            set country {string}
            set default-timezone {integer}
            set emergency-email <emergency-email-name1>, <emergency-email-name2>, ...
            set emergency-number <emergency-number-name1>, <emergency-number-name2>, ...
            set main-display-name {string}
            set main-number {string}
            set pbx-address-city {string}
            set pbx-address-province {string}
            set pbx-address-street {string}
        end
        config router-static
            Description: Configure static routes.
            edit <id>
                set comment {string}
                set dst {ipv4-classnet}
                set gateway {ipv4-address}
                set interface {string}
                set status [disable|enable]
                set voice-id {string}
            next
        end
        set sn {string}
        config sound-file
            Description: Configure sound file object.
            edit <name>
            next
        end
        config system-interface
            Description: Configure system interface.
            edit <name>
                set allowaccess {option1}, {option2}, ...
                set ip {ipv4-classnet-host}
                set mode [static|dhcp]
                set status [disable|enable]
                set webaccess {option1}, {option2}, ...
            next
        end
        config trunk-sip-peer
            Description: Configure FortiVoice trunk sip peer.
            edit <name>
                set caller-name {string}
                set caller-number {string}
                set max-channel {integer}
                set password {password}
                set sip-port {integer}
                set sip-server {string}
                set status [disable|enable]
                set username {string}
            next
        end
        set voice-profile {string}
    next
end
```

<!-- page 4143 -->
See the CLI Reference for details.

A new `config voice-controller prompt-language` command is available to configure prompt language:

```
config voice-controller prompt-language
    edit <name>
        set description <string>
    next
end
```

| **Field** | **Description** |
|---|---|
| `description <string>` | Lists the supported prompt languages for FortiVoice sound files. |

A new `config voice-controller voice-profile` command configures profiles that can be applied to managed FortiVoice devices, including login password override.

```
config voice-controller voice-profile
    edit <name>
        set login-passwd <password>
        set login-passwd-override {enable|disable}
    next
end
```

| **Field** | **Description** |
|---|---|
| `name` | FortiVoice profile name. |
| `login-passwd <password>` | Login password of the managed FortiVoice. |
| `login-passwd-override` `{enable \| disable}` | Enable/disable overriding the admin administrator password for a managed FortiVoice with the FortiGate admin administrator account password (default = disable). |
| **Field** | **Description** |
|  | • `enable`: Override a managed FortiVoice's admin administrator password. • `disable`: Use the managed FortiVoice admin administrator account password. |

<!-- page 4144 -->

New `execute voice-controller` commands are available:

```
execute voice-controller get-conn-status <voice-id>
execute voice-controller get-sync-status {all | voice-id <voice-id>}
execute voice-controller sound-file download <voice-id> <object-name> <language>
execute voice-controller voice-action factory-reset <voice-id>
```

| **Command** | **Description** |
|---|---|
| `get-conn-status` | Get FortiVoice connection status. |
| `get-sync-status` | Get current status of all FortiVoice device synchronization processes. Use `all` for all devices, or `voice-id <id>` for a specific device. |
| `sound-file download` | Download a sound file to a FortiVoice. Parameters: `<voice-id><object-` `name><language>`. |
| `voice-action factory-reset` | Set FortiVoice to factory default settings. |

New `diagnose voice-controller` commands are available:

```
diagnose voice-controller tunnel-status <voice-id>
diagnose voice-controller sound-file status-check <voice-id> <object-name> <language>
```

| **Command** | **Description** |
|---|---|
| `tunnel-status` | Voice-controller tunnel status for a managed FortiVoice device. |
| `sound-file status-check` | Voice-controller sound file status check. Parameters: `<voice-id><object-` `name><language>`. |

## Scope and limitations

- Requires FortiGate G models and later, with the following exceptions:

- FortiGate 900G and 901G are not supported.

- FortiGate-VM is not supported.

- FortiSwitch must be authorized and managed by FortiGate through FortiLink. See also Configuring FortiLink.

- FortiVoice appliance must be running v8.0.0 or later.

<!-- page 4145 -->

## Example

- FortiGate:  port16 is the FortiLink aggregate member, and FortiLink interface FLK_Voice uses 10.255.1.1.

- FortiSwitch:  connected to FortiGate through FortiLink; port5 connects to FortiVoice, port3 and port4 connect to FortiFone-380 phones. All ports use the `fortivoice.FLK_Voice` LLDP profile.

- FortiVoice:  obtains an IP on the voice VLAN (4091, 192.168.100.x) via DHCP Option 138, which delivers the FortiGate FortiLink IP.

- FortiFone:  auto-provisioned by FortiVoice over the voice VLAN.

In a typical scenario, a FortiVoice and FortiFone phones are connected to a FortiSwitch. The FortiVoice and FortiFone ports use default DHCP mode, and the FortiSwitch is connected to the FortiGate through a FortiLink port. The FortiGate first authorizes the FortiSwitch through the FortiLink interface.

Once the FortiSwitch is authorized, a Voice VLAN interface, which is automatically created as VLAN/4091 after the FortiSwitch is authorized, is configured with an IP address and DHCP enabled. The DHCP server uses Option 138 to deliver the FortiGate/voice-controller FortiLink IP address to the FortiVoice and FortiFone, so they can obtain IP addresses.

If the FortiLink interface and the Voice VLAN use different subnets (for example, FortiLink interface is using the default 10.255.1.1 and Voice VLAN is using 192.168.x.x), an explicit firewall policy must be configured to allow traffic between the FortiLink and Voice VLAN.

From the FortiGate `switch-controller managed-switch`, the ports connected to the FortiVoice and FortiFone are configured with the `fortivoice.<fortilink>` LLDP profile instead of the default LLDP profile. This automates voice phone configuration and power delivery. The ports must also allow the Voice VLAN or all VLANs.

The voice-controller discovery and authorization status can be viewed with `execute voice-controller get-conn-status`. Once discovered, the FortiVoice device appears in `config voice-controller managed-voice`; setting `fve-admin enable` authorizes the FortiVoice as a managed device.

This section includes the following examples:

- Example 1: Discover and authorize FortiVoice through FortiLink on page 4146

- Example 2: Log in to FortiVoice with login password override on page 4150

- Example 3: Configure extension users and register phones on page 4151

- Example 4: Configure FortiVoice settings on page 4154

- Example 5: View voice-controller event logs on page 4156

- Example 6: Return FortiVoice to factory settings on page 4158

<!-- page 4146 -->

### Example 1: Discover and authorize FortiVoice through FortiLink

**To discover and authorize FortiVoice through FortiLink:**

**1.** Create the FortiLink interface for FortiSwitch management: The FortiLink interface named `FLK_Voice` is created for FortiSwitch management.

```
config system interface
    edit "FLK_Voice"
        set vdom "vd1"
        set fortilink enable
        set ip 10.255.1.1 255.255.255.0
        set allowaccess ping fabric
        set type aggregate
        set member "port16"
        set lldp-reception enable
        set lldp-transmission enable
        set ip-managed-by-fortiipam disable
        set switch-controller-nac "FLK_Voice"
        set switch-controller-dynamic "FLK_Voice"
        set switch-controller-fortilink-settings "FLK_Voice"
        set lacp-mode static
    next
end
```

**2.** Verify the FortiSwitch status is authorized and up:

```
# execute switch-controller get-conn-status
Managed-devices in current vdom vd1:
FortiLink interface : FLK_Voice
SWITCH-ID
                          VERSION
                                            STATUS
                                                            FLAG
                                                                   ADDRESS
                                                                                     JOIN-
TIME
                  SERIAL
S108FFTV23021347
                          v7.6.6 (1137)
                                            Authorized/Up
                                                            2
                                                                   10.255.1.2
                                                                                     Tue Jun
23 15:56:26 2026
                  S108FFTV23021347
```

**3.** Configure the FortiLink settings: Remove voice VLAN from `nac-segment-vlans`, so voice VLAN can be configured independently later.

```
config switch-controller fortilink-settings
    edit "FLK_Voice"
        set fortilink "FLK_Voice"
        config nac-ports
            set onboarding-vlan "onboarding.56"
            set lan-segment enabled
            set nac-lan-interface "nac_segment.56"
            set nac-segment-vlans "video.56"
        end
    next
end
```

**4.** Configure the voice VLAN interface with DHCP.

<!-- page 4147 -->

In this example, voice.vlan/4091 is configured with DHCP enabled and using 192.168.100.20-200 subnets for FortiVoice/FortiFone.

```
config system interface
    edit "voice.56"
        set vdom "vd1"
        set ip 192.168.100.11 255.255.255.0
        set allowaccess ping https ssh http fgfm fabric
        set description "Fortivoice VLAN"
        set alias "voice.FLK_Voice"
        set device-identification enable
        set switch-controller-feature voice
        set interface "FLK_Voice"
        set vlanid 4091
    next
end
```

**5.** Configure the DHCP server with Option 138. DHCP Option 138 delivers the FortiGate FortiLink IP (10.255.1.1) to the FortiVoice and FortiFone, so they can discover the voice-controller. FortiVoice/FortiFone lease status can be viewed with `execute dhcp lease-list` or from the GUI dashboard.

```
config system dhcp server
    edit 5
        set dns-service default
        set default-gateway 192.168.100.11
        set netmask 255.255.255.0
        set interface "voice.56"
        config ip-range
            edit 1
                set start-ip 192.168.100.20
                set end-ip 192.168.100.200
            next
        end
        set timezone-option default
        config options
            edit 1
                set code 138
                set type ip
                set ip 10.255.1.1
            next
        end
    next
end
```

**6.** Configure the FortiSwitch ports with the FortiVoice LLDP profile. Ports connected to FortiVoice (port5) and FortiFone (port3, port4) must allow the voice VLAN or all VLANs and use the `fortivoice.FLK_Voice` LLDP profile to automate voice phone configuration and power delivery.

```
config switch-controller managed-switch
    edit "S108FFTV23021347"
        set sn "S108FFTV23021347"
        set fsw-wan1-peer "FLK_Voice"
        set fsw-wan1-admin enable
        set poe-detection-type 1
        set version 1
        set max-allowed-trunk-members 8
        config ports
            edit "port3"
                set poe-capable 1
                set vlan "_default.56"
                set allowed-vlans-all enable
                set untagged-vlans "quarantine.56"
                set lldp-profile "fortivoice.FLK_Voice"
                set export-to "vd1"
                set mac-addr 74:78:a6:e3:c8:bb
            next
            edit "port4"
                set poe-capable 1
                set vlan "_default.56"
                set allowed-vlans-all enable
                set untagged-vlans "quarantine.56"
                set lldp-profile "fortivoice.FLK_Voice"
                set export-to "vd1"
                set mac-addr 74:78:a6:e3:c8:bc
            next
            edit "port5"
                set poe-capable 1
                set vlan "_default.56"
                set allowed-vlans-all enable
                set untagged-vlans "quarantine.56"
                set lldp-profile "fortivoice.FLK_Voice"
                set export-to "vd1"
                set mac-addr 74:78:a6:e3:c8:bd
            next
        end
    next
end
```

<!-- page 4148 -->
**7.** Configure firewall policies between FortiLink and voice VLAN. Because the FortiLink interface (10.255.1.1) and the voice VLAN (192.168.100.x) use different subnets, explicit firewall policies are required:

```
config firewall policy
    edit 1
        set srcintf "FLK_Voice"
        set dstintf "voice.56"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
    edit 2
        set srcintf "voice.56"
        set dstintf "FLK_Voice"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
    next
end
```

<!-- page 4149 -->
**8.** View discovery status: The FortiVoice device (FO50G2TX23000431) appears as `Discovered/Down`.

```
# execute voice-controller get-conn-status
Managed-Voice devices in current vdom vd1:
FortiLink interface : FLK_Voice
VOICE-ID
                  VERSION
                                    STATUS
                                                      FLAG
                                                             ADDRESS
                                                                                 JOIN-TIME
          SERIAL
FO50G2TX23000431
                  N/A
                                    Discovered/Down
                                                      2
                                                                                 N/A
         FO50G2TX23000431
         Flags: C=config sync, E=config sync error, 2=L2, T=tunnel
         Managed-Voices: 1 (UP: 0 DOWN: 1 MAX: 300)
```

**9.** Verify the auto-created managed-voice entry. After discovery, a managed-voice entry is automatically created with default settings:

```
config voice-controller managed-voice
    edit "FO50G2TX23000431"
        set sn "FO50G2TX23000431"
        set fve-peer "FLK_Voice"
        config system-interface
            edit "port1"
                set ip 0.0.0.0 0.0.0.0
            next
        end
        config sound-file
            edit "callback_prompt_default"
            next
            edit "greeting_default"
            next
            edit "music_on_hold_default"
            next
            edit "welcome_default"
            next
        end
        config auto-attendant
            edit "auto_attendant_default"
                set auto-attendant-name "default"
                set ring-duration 4
                config key-action
                    edit "0"
                        set action dial-operator
                    next
                    edit "#"
                        set action lookup-name-directory
                    next
                end
            next
        end
    next
end
```

<!-- page 4150 -->
**10.** Authorize the FortiVoice as a managed device.

```
config voice-controller managed-voice
    edit "FO50G2TX23000431"
        set fve-admin enable
    next
end
```

**11.** Verify the FortiVoice is authorized and up. The FortiVoice is now `Authorized/Up`.

```
FGT-A (vd1) # execute voice-controller get-conn-status
Managed-Voice devices in current vdom vd1:
FortiLink interface : FLK_Voice
VOICE-ID
                  VERSION
                                    STATUS
                                                      FLAG
                                                             ADDRESS
                                                                                 JOIN-TIME
          SERIAL
FO50G2TX23000431
                  v8.0.0 (107)
                                    Authorized/Up
                                                      2
                                                             192.168.100.22
                                                                                 Tue Jun 16
17:42:26 2026
               FO50G2TX23000431
         Flags: C=config sync, E=config sync error, 2=L2, T=tunnel
         Managed-Voices: 1 (UP: 1 DOWN: 0 MAX: 300)
```

### Example 2: Log in to FortiVoice with login password override

**To configure the password override:**

**1.** Configure the voice-profile with login password override:

```
config voice-controller voice-profile
    edit "1"
        set login-passwd-override enable
        set login-passwd ENC
    next
end
```

**2.** Apply the voice-profile to the managed FortiVoice

<!-- page 4151 -->

```
config voice-controller managed-voice
    edit "FO50G2TX23000431"
        set sn "FO50G2TX23000431"
        set fve-peer "FLK_Voice"
        set fve-admin enable
        set voice-profile "1"
    next
end
```

**To log in using the password override:**

**1.** On FortiGate, use SSH and the password override to log in to the FortiVoice:

```
FGT-A (vd1) # execute ssh admin@192.168.100.22
(admin@192.168.100.22) Password:
FO50G2TX23000431 #
FO50G2TX23000431 # get sys status
Version:
                                         FortiVoice-50G v8.0.0, build107, 2026.06.11 (Debug)
Architecture:
                                         64-bit ARM
```

**2.** On FortiVoice, a FortiLink sub-interface is automatically. The `fortilink` interface is automatically created as a VLAN sub-interface of port2, in DHCP mode, with the IP obtained from the voice VLAN.

```
FO50G2TX23000431 # get sys interface
== [ port1 ] (2026-06-18 17:40:44)
type: physical
                  mode: static
                                  redundant-primary: 0
                                                         ip: 0.0.0.0/0
                                                                          ip6: ::/0
allowaccess:
                webaccess:
                              status: up
== [ port2 ]
type: physical
                  mode: static
                                  redundant-primary: 0
                                                         ip: 192.168.2.99/24
                                                                                ip6: ::/0
allowaccess: https ping ssh ntp ldap sippnp
                                               webaccess: admin user-portal
                                                                              status: up
== [ fortilink ] (2026-06-18 17:39:34)
type: vlan
              mode: dhcp
                            redundant-primary: 0
                                                   allowaccess: https ping ssh snmp http ldap
sippnp mdns
               webaccess: admin user-portal
                                               status: up
                                                            interface: port2
                                                                                ip:
192.168.100.22/24
                     ip6: ::/0
Number of items: 3
```

### Example 3: Configure extension users and register phones

Configure extension users under the managed-voice device. Each extension user defines a display name, extension number, sound language, SIP password, and the MAC address of the associated FortiFone.

**To configure extension users and register phones:**

**1.** Configure extension users: The following extension users or numbers are created: 1000, 1001, 1004, 1005.

<!-- page 4152 -->

```
config voice-controller managed-voice
    edit "FO50G2TX23000431"
        set sn "FO50G2TX23000431"
        set fve-peer "FLK_Voice"
        set fve-admin enable
        set voice-profile "1"
        config extension-user
            edit "1000"
                set display-name "FONE380-1000"
                set number "1000"
                set sound-language "en"
                set sip-password ENC ...
                set mac-main 48:3a:02:a5:91:f3
            next
            edit "1001"
                set display-name "FONE380-1001"
                set number "1001"
                set sound-language "en"
                set sip-password ENC ...
                set mac-main 48:3a:02:a5:92:86
            next
            edit "1004"
                set number "1004"
                set sip-password ENC ...
                set mac-main 48:3a:02:a5:91:f3
            next
            edit "1005"
                set number "1005"
                set sip-password ENC ...
                set mac-main 48:3a:02:a5:92:86
            next
        end
    next
end
```

**2.** On FortiVoice, the extension users are synchronized from FortiGate, and the FortiFone phones are registered with FortiVoice auto-provisioning:

```
FO50G2TX23000431 # show extension user
config extension user
    edit 1004
        set ext-level ext-call-center
        set number 1004
        set sip-password ENC ...
        config sip-device
            edit 1
                set phone-device 48:3a:02:a5:91:f3
            next
        end
        set softclient-custom-userid 1004_Mobile
    next
    edit 1005
        set ext-level ext-call-center
        set number 1005
        set sip-password ENC ...
        config sip-device
            edit 1
                set phone-device 48:3a:02:a5:92:86
            next
        end
        set softclient-custom-userid 1005_Mobile
    next
    edit 1000
        set ext-level ext-call-center
        set number 1000
        set display-name FONE380-1000
        set sip-password ENC ...
        config sip-device
            edit 1
                set phone-device 48:3a:02:a5:91:f3
            next
        end
        set softclient-custom-userid 1000_Mobile
    next
    edit 1001
        set ext-level ext-call-center
        set number 1001
        set display-name FONE380-1001
        set sip-password ENC ...
        config sip-device
            edit 1
                set phone-device 48:3a:02:a5:92:86
            next
        end
        set softclient-custom-userid 1001_Mobile
    next
end
```

<!-- page 4153 -->
Phone registration statistics show the FortiFone-380B phones auto-provisioned and registered:

```
FO50G2TX23000431 # diagnose phone firmware active-statistics
System Time:
              2026-08-13 17:03:25 PDT (Uptime: 0d 5h 7m)
phone type: FortiFone-380B; firmware version: 3.0.23.373; phone count: 1
phone type: FortiFone-380B; firmware version: 7.2.0.216; phone count: 1
```

The registered FortiFone devices also appear in the managed FortiVoice GUI.

<!-- page 4154 -->

### Example 4: Configure FortiVoice settings

The FortiGate can configure system interface, static route, PBX location, and extension ring group via managed-voice, then push the configuration to the FortiVoice.

**To configure FortiVoice:**

**1.** On Fortigate, configure the following for FortiVoice:

- Interface

- Static route

- PBX location information

- Extension number

```
config voice-controller managed-voice
    edit "FO50G2TX23000431"
        set sn "FO50G2TX23000431"
        set fve-peer "FLK_Voice"
        set fve-admin enable
        set voice-profile "1"
        config system-interface
            edit "port1"
                set ip 172.17.200.20 255.255.255.0
                set allowaccess http https ldap mdns ntp ping sippnp snmp ssh
            next
        end
        config router-static
            edit 1
                set dst 0.0.0.0 0.0.0.0
                set gateway 172.17.200.254
                set interface "port1"
            next
        end
        config pbx-location
            set country "CANADA"
            set area-code "001"
            set main-display-name "604"
            set emergency-number "911"
            set pbx-address-street "4190-STILL-CREEK"
            set pbx-address-city "VANCOUVER"
            set pbx-address-province "BC"
            set contact-email "xxx@fortinet.com"
        end
        config extension-ring-group
            edit "ringgrp"
                set display-name "ring-grp"
                set number "6041"
                set mode ring-sequential
                set members "1001"
                set timeout 30
                set external-numbers "123456"
                set caller-id-option prefix
            next
        end
    next
end
```

<!-- page 4155 -->
**2.** On the FortiVoice, verify that the configuration has been pushed from FortiGate:

- System interface:

```
FO50G2TX23000431 # show system interface
config system interface
    edit port1
        set ip 172.17.200.20/24
        set allowaccess https ping ssh snmp http ntp ldap sippnp mdns
    next
    edit port2
        set ip 192.168.2.99/24
        set allowaccess https ping ssh ntp ldap sippnp
    next
    edit fortilink
        set type vlan
        set mode dhcp
        set allowaccess https ping ssh snmp http ldap sippnp mdns
        set vlanid 4091
        set interface port2
    next
end
```

- Static route:

```
FO50G2TX23000431 # show system route
config system route
    edit 1
        set gateway 172.17.200.254
        set interface port1
    next
end
```

- PBX location:

```
FO50G2TX23000431 # show pbx location
config pbx location
    set country CANADA
    set area-code 001
    set main-display-name 604
    set pbx-address-street 4190-STILL-CREEK
    set pbx-address-city VANCOUVER
    set pbx-address-province BC
    set contact-email xxx@fortinet.com
end
```

- Extension ring group:

<!-- page 4156 -->

```
FO50G2TX23000431 # show extension ring-group
config extension ring-group
    edit ringgrp
        set number 6041
        set display-name ring-grp
        set members 1001
        set mode ring-sequential
        set timeout 30
        set external-numbers 123456
        set caller-id-option prefix
        config call-handling
        end
    next
end
```

### Example 5: View voice-controller event logs

The FortiGate generates raw event logs for voice-controller activity. Following are the voice-controller log IDs:

| **logid** | **level** | **logdesc field** | **Description** |
|---|---|---|---|
| 0121028850 | notice | Voice-controller FortiLink new connection | A new FortiLink HTTPS connection was established. |
| 0121028851 | critical | Voice-controller FortiLink connection down | The FortiLink HTTPS tunnel went down. |
| 0121028852 | information | Voice-controller FortiLink received bootstrap | Bootstrap information was received from the FortiVoice. |
| 0121028853 | notice | Voice-controller FortiLink tunnel online | The FortiLink HTTPS tunnel is online. |
| 0121028854 | critical | Voice-controller FortiLink tunnel offline | The FortiLink HTTPS tunnel is offline. |

**To view voice-controller event logs:**

**1.** Set the log filter to display voice-controller events:

```
FGT-A (vd1) # execute log filter category 1
FGT-A (vd1) # execute log filter field subtype voice-controller
FGT-A (vd1) # execute log filter dump
category: event
device: memory
start-line: 1
view-lines: 10
max-checklines: 0
HA member:
log search mode: on-demand
pre-fetch-pages: 2
Filter: ( subtype "voice-controller" )
Oftp search string: (and (or subtype=="voice-controller" not-exact))
```

<!-- page 4157 -->
**2.** View the logs:

```
FGT-A (vd1) # execute log display
8 logs found.
8 logs returned.
1: date=2026-06-25 time=14:21:37 eventtime=1782422496911563441 tz="-0700" logid="0121028853"
type="event" subtype="voice-controller" level="notice" vd="vd1" logdesc="Voice-controller
Fortilink tunnel online" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
name="FO50G2TX23000431" msg="FortiLink HTTPS tunnel online"
2: date=2026-06-25 time=14:21:37 eventtime=1782422496863208929 tz="-0700" logid="0121028852"
type="event" subtype="voice-controller" level="information" vd="vd1" logdesc="Voice-controller
Fortilink received bootstrap" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
msg="FortiLink HTTPS received bootstrap ip:192.168.100.20 port:50878 voice-local-
ip:192.168.100.20"
3: date=2026-06-25 time=14:21:37 eventtime=1782422496859804621 tz="-0700" logid="0121028850"
type="event" subtype="voice-controller" level="notice" vd="vd1" logdesc="Voice-controller
Fortilink new connection" user="Voice-Controller" ui="fltund" msg="FortiLink HTTPS new
connection IP:192.168.100.20 port:50878"
4: date=2026-06-25 time=12:49:56 eventtime=1782416996184624932 tz="-0700" logid="0121028851"
type="event" subtype="voice-controller" level="critical" vd="vd1" logdesc="Voice-controller
Fortilink connection down" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
msg="FortiLink HTTPS tunnel down ip:192.168.100.20 port:34640 voice-local-ip:192.168.100.20"
5: date=2026-06-25 time=12:49:56 eventtime=1782416996184604640 tz="-0700" logid="0121028854"
type="event" subtype="voice-controller" level="critical" vd="vd1" logdesc="Voice-controller
Fortilink tunnel offline" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
name="FO50G2TX23000431" msg="FortiLink HTTPS tunnel offline"
6: date=2026-06-25 time=12:48:48 eventtime=1782416927868232944 tz="-0700" logid="0121028853"
type="event" subtype="voice-controller" level="notice" vd="vd1" logdesc="Voice-controller
Fortilink tunnel online" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
name="FO50G2TX23000431" msg="FortiLink HTTPS tunnel online"
7: date=2026-06-25 time=12:48:48 eventtime=1782416927864765493 tz="-0700" logid="0121028852"
type="event" subtype="voice-controller" level="information" vd="vd1" logdesc="Voice-controller
Fortilink received bootstrap" user="Voice-Controller" ui="fltund" sn="FO50G2TX23000431"
msg="FortiLink HTTPS received bootstrap ip:192.168.100.20 port:34640 voice-local-
ip:192.168.100.20"
8: date=2026-06-25 time=12:48:48 eventtime=1782416927861424427 tz="-0700" logid="0121028850"
type="event" subtype="voice-controller" level="notice" vd="vd1" logdesc="Voice-controller
Fortilink new connection" user="Voice-Controller" ui="fltund" msg="FortiLink HTTPS new
connection IP:192.168.100.20 port:34640"
```

<!-- page 4158 -->
### Example 6: Return FortiVoice to factory settings

FortiGate can initiate a factory reset on a managed FortiVoice device.

**To initiate a factory reset:**

**1.** On FortiGate, initiate a factory reset:

```
FGT-A (vdom1) # execute voice-controller voice-action factory-reset FO50G2TX23000431
This action will return the FortiSwitch to factory default
Do you want to continue? (y/n)y
Please wait...
Factory reset FortiVoice FO50G2TX23000431 request is OK ...
```

**2.** On the FortiVoice, the factory reset process begins:

```
FO50G2TX23000431 #
The system begins to prepare the disk...
** partitioning system
[ 6325.439780] EXT4-fs (mmcblk0p3): mounting ext3 file system using the ext4 subsystem
[ 6325.459279] EXT4-fs (mmcblk0p3): mounted filesystem with ordered data mode. Opts: (null)
07.31-18:09:21 ** formatting system
 formatting partition /dev/mmcblk0p3 as ext3...
successful
 formatting partition /dev/mmcblk0p4 as ext3...
```

The FortiVoice resets and re-formats its partitions, returning to factory default settings.

<!-- page 4159 -->
