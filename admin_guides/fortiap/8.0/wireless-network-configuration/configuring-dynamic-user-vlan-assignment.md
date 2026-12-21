---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring dynamic user VLAN assignment"
pages: [128, 137]
---

# Configuring dynamic user VLAN assignment

<!-- page 128 -->

Clients connecting to the WiFi network can be assigned to a VLAN using the following VLAN assignment methods:

- VLAN assignment by RADIUS on page 129

- VLAN assignment by Name Tag on page 131

- VLAN assignment by FortiAP group on page 133

- VLAN assignment by VLAN pool on page 135

You can configure a FortiAP profile to assign a dynamic VLAN based on RADIUS attributes and VLAN pooling. The VLAN ID obtained from the RADIUS server takes precedence over the VLAN-Pool assigned VLAN. Once a client successfully authenticates, the wireless controller assigns a VLAN ID based on the Tunnel-Private-Group-ID attribute received in the RADIUS Access-Accept message. If this attribute is not provided, the wireless controller then defaults to assigning a VLAN ID from the local VLAN pool based on the FortiAP the client connects to.

<!-- page 129 -->

## VLAN assignment by RADIUS

You can assign each individual user to a VLAN based on information stored in the RADIUS authentication server. If the user's RADIUS record does not specify a VLAN ID, the user is assigned to the default VLAN for the SSID.

The RADIUS user attributes used for the VLAN ID assignment are:

| **Attribute type** | **Attributes value** | **Note** |
|---|---|---|
| IETF 64 (Tunnel-Type) | 13 | VLAN |
| IETF 65 (Tunnel-Medium-Type) | 6 | IEEE-802 |
| IETF 81 (Tunnel-Private-Group-ID) | 1–4094 | One VLAN ID per user. See Reserved VLAN IDs on page 36. You can assign via name tag. See VLAN assignment by Name Tag on page 131. |

To configure dynamic VLAN assignment, you need to:

**1.** Configure access to the RADIUS server. **2.** Create the SSID and enable dynamic VLAN assignment. **3.** Create a FortiAP Profile and add the local bridge mode SSID to it. **4.** Create the VLAN interfaces and their DHCP servers. **5.** Create security policies to allow communication from the VLAN interfaces to the Internet. **6.** Authorize the FortiAP unit and assign the FortiAP Profile to it.

**To configure access to the RADIUS server:**

**1.** Go to *User & Authentication > RADIUS Servers* and select *Create New*. **2.** Enter a *Name*, the name or IP address in *Primary Server IP/Name*, and the server secret in *Primary Server* *Secret*. **3.** Select *OK*.

**To create the dynamic VLAN SSID:**

**1.** Go to *WiFi and Switch Controller > SSIDs*, select *Create New > SSID* and enter:

| **Name** | An identifier, such as dynamic_vlan_ssid. |
|---|---|
| **Traffic Mode** | Local bridge or Tunnel, as needed. |
| **SSID** | An identifier, such as DYNSSID. |
| **Security Mode** | WPA2 Enterprise |
| **Authentication** | RADIUS Server. Select the RADIUS server that you configured. |

**2.** Select *OK*. **3.** Under Additional Settings, enable *Dynamic VLAN assignment*. If you do not see the toggle, you can enable from the CLI:

```
config wireless-controller vap
   edit dynamic_vlan_ssid
      set dynamic-vlan enable
      set vlanid 10
   end
```

<!-- page 130 -->
Optionally, you can also assign a VLAN ID to set the default VLAN for users without a VLAN assignment. See Reserved VLAN IDs on page 36.

**To create the FortiAP profile for the dynamic VLAN SSID:**

**1.** Go to *WiFi and Switch Controller > FortiAP Profiles*, select *Create New* and enter:

| **Name** | A name for the profile, such as dyn_vlan_profile. |
|---|---|
| **Platform** | The FortiAP model you are using. If you use more than one model of FortiAP, you will need a FortiAP Profile for each model. |

> **Radio 1 and Radio 2**

| **SSID** | Select the SSID you created (example dynamic_vlan_ssid). Do not add other SSIDs. |
|---|---|

**2.** Adjust other radio settings as needed. **3.** Select *OK*.

**To create the VLAN interfaces:**

**1.** Go to *Network > Interfaces* and select *Create New > Interface*. **2.** Enter:

| **Name** | A name for the VLAN interface, such as VLAN100. |
|---|---|
| **Interface** | The physical interface associated with the VLAN interface. |
| **VLAN ID** | The numeric VLAN ID, for example 100. |
| **Addressing mode** | Select Manual and enter the IP address / Network Mask for the virtual interface. |
| **DHCP Server** | Enable and then select Create New to create an address range. |

**3.** Select *OK*. **4.** Repeat the preceding steps to create other VLANs as needed.

Security policies determine which VLANs can communicate with which other interfaces. These are the simple Firewall Address policy without authentication. Users are assigned to the appropriate VLAN when they authenticate.

**To connect and authorize the FortiAP unit:**

**1.** Connect the FortiAP unit to the FortiGate unit. **2.** Go to *WiFi and Switch Controller > Managed FortiAPs*. **3.** When the FortiAP unit is listed, double-click the entry to edit it. **4.** In *FortiAP Profile*, select the FortiAP Profile that you created. **5.** Select *Authorize*.

<!-- page 131 -->

**6.** Select *OK*.

## VLAN assignment by Name Tag

Typically, users can be assigned to VLANs dynamically according to the Tunnel-Private-Group-Id RADIUS attribute returned from the Access-Accept message. The value can either match a particular VLAN-ID on a VLAN interface, or a text string that matches a VLAN interface name.

However, there is a another option to match based on a `vlan-name` table defined under the virtual AP. You can assign either a single VLAN ID per name, or assign multiple VLAN IDs per name, up to a maximum of 8 VLAN IDs. When assigning multiple VLAN IDs, the ID is determined by a Round-robin method to ensure optimal utilization of VLAN resources.

### Example use case

In the following example scenario, the customer site has set up the following topology:

- FortiAP broadcasts a bridge mode SSID with `dynamc-vlan` enabled;

- FortiGate needs to assign VLAN-ID=100 to the client if vlan-name is "voip", and assign multiple VLAN-IDs to the client if vlan-name is "data".

| **VLAN Name** | **VLAN ID** |
|---|---|
| `data` | 100, 200, 300 You can assign up to 8 VLAN IDs. |
| `voip` | 100 |

Instead of creating VLAN interfaces on the FortiGate and naming them "data" and "voip" respectively, you can add the `vlan-name` table in the SSID:

**To configure assigning VLAN IDs by VLAN name tag:**

**1.** Set up an SSID with `dynamic-vlan` enabled, and configure `vlan-name` with the IDs you want to assign under `vlan-id`.

<!-- page 132 -->

```
config wireless-controller vap
  edit "wifi.fap.02"
    set ssid "Example_SSID"
    set security wpa2-only-enterprise
    set voice-enterprise disable
    set auth radius
    set radius-server "peap"
    set schedule "always"
    set dynamic-vlan enable
    config vlan-name
      edit "data"
        set vlan-id 100 200 300
      next
      edit "voip"
        set vlan-id 100
      next
    end
  next
end
```

**2.** Create user accounts in the Radius server with the `Tunnel-Private-Group-Id` matching the previously configured `vlan-name`.

```
data
          Cleartext-Password := "123456"
          Tunnel-Type = "VLAN",
          Tunnel-Medium-Type = "IEEE-802",
          Tunnel-Private-Group-Id = data
voip
          Cleartext-Password := "123456"
          Tunnel-Type = "VLAN",
          Tunnel-Medium-Type = "IEEE-802",
          Tunnel-Private-Group-Id = voip
```

Once wireless clients connect to the SSID, the FortiGate wireless controller assigns VLAN ID based on its `Tunnel-Private-Group-Id`. If the `Tunnel-Private-Group-Id` is "voip", it will be assigned to VLAN ID 100. If the `Tunnel-Private-Group-Id` is "data", it will be assigned to either VLAN ID 100, 200, 300.

**To verify the clients connect and are assigned to the correct VLAN ID:**

**1.** Connect four WiFi clients with `user=data` to verify that they can be assigned to the VLAN IDs from the VLAN Pool 100, 200, and 300 using a Round-robin method: **a.** Connect the first client and verify that it is assigned VLAN ID 100.

```
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=100 ip=100.1.10.2 ip6=::
mac=00:0e:c9:9f:77:04 vci= host= user=data group= signal=-40 noise=-95 idle=25 bw=0 use=5
chan=48 radio_type=11N_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no
l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

**b.** Connect the second client and verify that it is assigned VLAN ID 200.

```
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=200 ip=100.2.10.2 ip6=::
mac=00:0e:ce:2d:e0:dd vci= host= user=data group= signal=-40 noise=-95 idle=0 bw=0 use=5
chan=48 radio_type=11N_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no
l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

<!-- page 133 -->
**c.** Connect the third client and verify that it is assigned VLAN ID 300.

```
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=300 ip=100.3.10.2
ip6=fe80::20e:95ff:fef3:f124 mac=00:0e:95:f3:f1:24 vci= host= user=data group=peap
signal=-41 noise=-95 idle=0 bw=0 use=5 chan=48 radio_type=11N_5G security=wpa2_only_
enterprise mpsk= encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,1.149.24.1:39198-0-0 --
0.0.0.0:0 0,0 online=yes mimo=2
```

**d.** Connect the fourth client and verify that it is assigned VLAN ID 100 again.

```
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=100 ip=100.1.10.3 ip6=::
mac=00:0e:44:9e:71:e5 vci= host= user=data group= signal=-40 noise=-95 idle=29 bw=0 use=5
chan=48 radio_type=11N_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no
l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

**2.** As a comparison, connect two WiFi clients stations with `user=voip`. They are assigned VLAN ID 100 as it matches the VLAN name "voip".

```
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=100 ip=100.1.10.5
ip6=fe80::20e:5cff:fe03:e411 mac=00:0e:5c:03:e4:11 vci= host= user=voip group=peap signal=-43
noise=-95 idle=14 bw=0 use=5 chan=48 radio_type=11N_5G security=wpa2_only_enterprise mpsk=
encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
vf=2 mpId=6 wtp=2 rId=2 wlan=wifi.fap.02 vlan_id=100 ip=100.1.10.4 ip6=::
mac=f8:e4:e3:d8:5e:af vci= host=WiFi-Client-2 user=voip group=peap signal=-39 noise=-95 idle=4
bw=0 use=5 chan=48 radio_type=11AX_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_
authed=no l3r=1,0 G=0.0.0.0:0,2.3.81.76:29193-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
```

**3.** Check the VLAN assignment count using the following diagnostic command: `Diagnose wpa wpd vlan-name` `<SSID_NAME>`.

```
# diagnose wpa wpad vlan-name Example_SSID
No SSID is configured in hostapd.
No SSID is configured in hostapd.
SSID config: SSID(Example_SSID) VAP(wifi.fap.02) refcnt(2)
        Vlan info (1): v100.wifi => 100
        Vlan info (2): v200.wifi => 200
        Vlan info (3): v300.wifi => 300
        Vlan info (4): wqtn.50.wifi.fa => 4093
        Vlan info (5): data => 100(2) 200(1) 300(1)
        Vlan info (6): voip => 100(2)
```

## VLAN assignment by FortiAP group

VLANs can be assigned dynamically based on FortiAP groups. Dynamic VLAN assignment allows the same SSID to be deployed to many APs, avoiding the need to produce multiple SSIDs.

<!-- page 134 -->

You can create FortiAP groups to manage multiple APs at once. Grouping an AP enables you to apply assign VLANs to all the APs in that group, simplifying the administrative workload. For example, you can group APs based on the floor or section of the office they are installed on. Each AP can belong to one group only. This feature is useful in large deployments as you can break down the broadcast domain, rather than putting all wireless clients into a single subnet. You can also apply security inspections and firewall rules based on the location of the wireless clients, providing you with more granular control over wireless traffic.

To create a FortiAP group, navigate to *WiFi and Switch Controller > Managed FortiAPs* and click *Create New* *> Managed AP Group*. For more information about FortiAP groups, see FortiAP groups on page 271.

Assigning multiple FortiAP groups to a VLAN entry is only available from the CLI.

**To assign a VLAN by FortiAP group - GUI:**

**1.** Navigate to *WiFi and Switch Controller > SSIDs* to define an SSID. **2.** Enable *VLAN Pooling* and select *Managed AP Group* to assign a VLAN ID to a specified group. You can also choose other methods of assigning VLAN IDs (see Load balancing on page 135). **3.** Click *Create New* to enter the VLAN ID you want to assign and the AP group you want to apply the ID to.

**4.** Click *OK* to save.

**To assign a VLAN by FortiAP group - CLI:**

**1.** Create several FortiAP groups.

```
config wireless-controller wtp-group
  edit "group1"
    set wtps "FP233GTF22000023" "FWF81F-WIFI0"
  next
  edit "group2"
    set wtps "FP231FTF20000041" "FP231FTF23037047"
  next
  edit "group3"
    set wtps "FP431FTF20012724"
  next
  edit "group4"
    set wtps "FP231FTF20000051"
  next
end
```

**2.** Create an SSID, set VLAN pooling to `wtp-group`, and then assign the FortiAP groups you created a VLAN entry.

<!-- page 135 -->

```
config wireless-controller vap
  edit "wifi2"
    set vlan-pooling wtp-group
    config vlan-pool
      edit 101
        set wtp-group "group1" "group2"
      next
      edit 102
        set wtp-group "group3" "group4"
      next
    end
  next
end
```

In this example, VLAN 101 or 102 is assigned to the client depending on which FortiAP group it connects to. If the client connects to FP231FTF23037047, which belongs to `group2`, then the client is assigned `vlan_` `id=101`.

## VLAN assignment by VLAN pool

You can define VLAN pooling and load balancing VLANs on the SSID configuration page. FortiGate automatically adds all load balancing VLANs to a zone based on the SSID they were defined in. VLANs are tied to the SSID interface, the zone name includes the SSID interface name followed by `.zone`. You must configure the network and DHCP options for each VLAN ID.

In an SSID, you can define a VLAN pool. As clients associate to an AP, they are assigned to a VLAN. A VLAN pool can:

- assign a specific VLAN based on the AP's FortiAP group, usually for network configuration reasons,

- assign wireless clients with static IP addresses to a corresponding VLAN based on subnet, or

- assign one of several available VLANs for network load balancing purposes (tunnel mode SSIDs only).

See Reserved VLAN IDs on page 36.

If the VLAN pool contains no valid VLAN ID, the SSID static VLAN ID setting is used.

### Load balancing

VLAN pooling load balancing is available only for SSIDs operating in tunnel mode. There are two VLAN pooling methods available to provide load balancing options for wireless clients:

- **Round robin** - Assigns the least busy VLAN (the VLAN with the smallest number of clients) to new clients from the VLAN pool. When using the Round robin method, you can also map clients with a specific subnet to a specified VLAN.

- **Hash** - Identifies which VLAN to use based on the hash value of the current number of clients connected to the SSID and the number of VLANs available in the pool.

<!-- page 136 -->

**To assign a VLAN load balancing method - GUI:**

**1.** Navigate to *WiFi and Switch Controller > SSIDs* to define an SSID. **2.** Enable *VLAN Pooling* and select a load balancing method.

- *Round Robin*: Assigns the next VLAN ID to each device as it is detected.

- *Hash*: Always assigns the same VLAN ID to a specific device.

**3.** Click *Create New* to enter the VLAN ID you want to assign. **4.** Click *OK* to save.

**To assign a VLAN by round-robin selection - CLI:**

In this example, VLAN 101, 102, or 103 is assigned using the round-robin method:

```
config wireless-controller vap
  edit wlan
    set vlan-pooling round-robin
    config vlan-pool
      edit 101
      edit 102
      edit 103
    end
  next
end
```

**To assign a VLAN to clients with a static IP - CLI:**

In this example, VLAN 10 is set so the VLAN ID is assigned using the Round-robin method based on the subnetwork range. Meanwhile VLAN 20 is excluded from Round-robin selection but also assigned based on the subnetwork range.

```
  config wireless-controller vap
   edit "vpool"
     set vlan-pooling round-robin
     config vlan-pool
       edit 10
         set rrobin enable
         set network "192.168.1.0/24"
       edit 20
         set rrobin disable
         set network "192.168.2.0/24"
     end
  next
end
```

<!-- page 137 -->
**To assign a VLAN by hash-based selection - CLI:**

In this example, VLAN 101, 102, or 103 is assigned using the hash method:

```
config wireless-controller vap
   edit wlan
      set vlan-pooling hash
      config vlan-pool
         edit 101
         next
         edit 102
         next
         edit 103
         end
      end
   end
```
