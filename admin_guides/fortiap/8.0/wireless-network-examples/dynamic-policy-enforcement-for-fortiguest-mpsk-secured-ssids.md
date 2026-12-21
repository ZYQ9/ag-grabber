---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network examples"
title: "Dynamic policy enforcement for FortiGuest MPSK-secured SSIDs"
pages: [451, 455]
---

# Dynamic policy enforcement for FortiGuest MPSK-secured SSIDs

<!-- page 451 -->

FortiGate can support dynamic policy enforcement for FortiGuest MPSK-secured SSIDs (see User self-registration of MPSKs through FortiGuest on page 157). When a client connects through a WPA2-Personal or WPA3-SAE SSID, the controller can process the user and group information directly from the RADIUS Access-Accept message and automatically apply the correct security policies and access levels on the connecting device based on its FortiGuest credentials.

## Example configuration

In this example, a network administrator creates a FortiGuest authorization profile for guests, a user group, and then creates a single guest user account associated with a specific device that is added to the user group. The administrator then configures a FortiGate to apply specific policies to members of that FortiGuest user group.

When the guest user connects to a secured SSID with that device, FortiGate policies are automatically applied.

**To configure an MPSK key and Authorization policy on FortiGuest:**

For more information on using FortiGuest, refer to the *FortiGuest User Guide*.

**1.** From FortiGuest, go to *Network Access Policies > Authorization Profiles* and create or edit an Authorization Profile. **2.** Add the *Fortinet-Group-Name* attribute and set the value to *"wifi-guest-group*". **3.** Go to *Accounts > Managed Accounts* and create a user account, for example *test@fortinet.com*, and set the account group to *wifi-guest-group*. **4.** Go to *Accounts > Manage MPSK* and create an MPSK key with the following:

| *Name* | new-mpsk |
|---|---|
| *Static VLAN* | 100 |
| *User Account* | test@fortinet.com |
| *Devices* | Enter the MAC address of the device associated with the user account. For example, F8-E4-E3-D8- 5E-AF |

<!-- page 452 -->

**To configure the FortiGate to accept the FortiGuest MPSK and apply policies - CLI:**

**1.** From the FortiGate, create a User Group with the name "`wifi-guest-group`" to match the *Fortinet-Group-* *Name* attribute you configured in FortiGuest.

```
config user group
  edit "wifi-guest-group"
end
```

**2.** Configure the external FortiGuest server with the FortiGuest server IP.

```
config user radius
    edit "fortiguest"
        set server "172.16.200.117"
        set secret *
        set radius-coa enable
        set require-message-authenticator disable
        set acct-all-servers enable
        config accounting-server
            edit 2
                set status enable
                set server "172.16.200.55"
                set secret *
            next
        end
    next
end
```

**3.** Create an MPSK profile, enable MPSK external server authentication, and apply the external FortiGuest server you created (`fortiguest`).

```
config wireless-controller mpsk-profile
    edit "wifi-guest"
        set mpsk-external-server-auth enable
        set mpsk-external-server "fortiguest"
    next
end
```

**4.** Apply the MPSK profile to a VAP.

```
config wireless-controller vap
    edit "wifi"
        set ssid "FOS_81F_MPSK"
        set schedule "always"
        set mpsk-profile "wifi-guest"
        set dynamic-vlan enable
    next
end
```

**5.** Create a sub-VLAN interface (`wifi.v1`), set the VLAN ID to `100`, and apply the VAP interface you created (`wifi`).

<!-- page 453 -->

```
config system interface
    edit "wifi.v1"
        set vdom "root"
        set ip 10.100.80.1 255.255.255.0
        set allowaccess ping
        set device-identification enable
        set role lan
        set snmp-index 47
        set ip-managed-by-fortiipam disable
        set interface "wifi"
        set vlanid 100
    next
end
```

**6.** Then apply the sub-VLAN interface you created to a DHCP server.

```
config system dhcp server
    edit 12
        set forticlient-on-net-status disable
        set dns-service default
        set default-gateway 10.100.80.1
        set netmask 255.255.255.0
        set interface "wifi.v1"
        config ip-range
            edit 1
                set start-ip 10.100.80.2
                set end-ip 10.100.80.254
            next
        end
    next
end
```

**7.** Create a firewall policy accepting traffic from "wifi.v1" to "wan1" and set the User Group to `wifi-guest-group.`

```
config firewall policy
    edit 4
        set name "wifi.v1"
        set srcintf "wifi.v1"
        set dstintf "wan1"
        set action accept
        set srcaddr "all"
        set dstaddr "all"
        set schedule "always"
        set service "ALL"
        set nat enable
        set groups "wifi-guest-group"
    next
end
```

<!-- page 454 -->
**To verify the FortiGate can accept FortiGuest MPSK users and can apply firewall policies:**

**1.** Connect the wireless client with the configured MPSK key from FortiGuest to the SSID and confirm the following:

- The client can be assigned to VLAN ID 100,  and get the correct IP(*10.100.80.2*) from the sub-VLAN interface (*wifi.v1*).

- The client can receive the correct User Name (*test@fortinet.com*) and Group Name (*wifi-guest-group*) from FortiGuest

- The MPSK name (*new-mpsk*) can be received from FortiGuest and is recorded in the wireless station list

```
diagnose wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=2 rId=2 wlan=wifi vlan_id=100(dynamic) ip=10.100.80.2 ip6=::
mac=f8:e4:e3:d8:5e:af vci= host=WiFi-Client-2 user=test@fortinet.com group=wifi-guest-group
signal=-45 noise=-95 idle=7 bw=2 use=5 chan=149 radio_type=11AX_5G security=wpa2_only_personal
mpsk=new-mpsk encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0
online=yes mimo=2
```

**2.** Confirm that a firewall authentication session of the wireless station can be created.

```
diagnose firewall auth list
10.100.80.2, test@fortinet.com
    src_mac: f8:e4:e3:d8:5e:af
    type: wsso, id: 0, duration: 16, idled: 16
    expire: 1184, allow-idle: 1200
    packets: in 0 out 0, bytes: in 0 out 0
    group_id: 7
    group_name: wifi-guest-group
```

<!-- page 455 -->
