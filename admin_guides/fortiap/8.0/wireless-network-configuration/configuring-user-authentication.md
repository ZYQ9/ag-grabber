---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring user authentication"
pages: [143, 169]
---

# Configuring user authentication

<!-- page 143 -->

You can perform user authentication when the wireless client joins the wireless network and when the wireless user communicates with another network through a firewall policy.

You can use the following methods to authenticate connecting clients:

- WPA2 and WPA3 Enterprise authentication on page 143 o Custom RADIUS NAS-ID on page 145 o Using Filter-ID for RADIUS authentication on page 148

- WiFi single sign-on (WSSO) authentication on page 151

- Assigning WiFi users to VLANs dynamically on page 152

- MAC-based authentication on page 152

- User self-registration of MPSKs through FortiGuest on page 157

- Authenticating guest WiFi users on page 160

- Authenticating wireless clients with SAML credentials o You can configure SAML user groups and apply it to a captive portal through a tunnel mode SSID. Then you can configure both a captive portal exempt firewall policy to allow wireless clients to contact the SAML IDP and a firewall policy with the SAML user group applied to allow authenticated traffic. When wireless clients connect to the SSID, they will be redirected to a login page for wireless authentication using SAML. For configuration information, see Captive portal authentication using SAML credentials on page 102.

- 802.1X authentication

- Configuring 802.1X supplicant on LAN on page 161

- Configure NAS-Filter-Rule attribute to set up dACL on page 166

- RADIUS authentication survivability for 802.1X SSIDs on page 167

## WPA2 and WPA3 Enterprise authentication

WEP and WPA-Personal security rely on legitimate users knowing the correct key or passphrase for the wireless network. However, the more users you have, the more likely it is that the key or passphrase will become known to unauthorized people. WPA-Enterprise and captive portal security provide separate credentials for each user. User accounts can be managed through FortiGate user groups or an external RADIUS authentication server.

<!-- page 144 -->

Enterprise authentication can be based on the local FortiGate user database or on a remote RADIUS server. Local authentication is essentially the same for wireless users as it is for wired users, except that authentication for wireless users occurs when they associate their device with the AP. Therefore, enterprise authentication must be configured in the SSID. Wireless users can belong to user groups just the same as wired users and security policies will determine which network services they can access.

The Wi-Fi Alliance requires all Wi-Fi 6 and 7 certified devices to support WPA3. WPA3 improves on WPA2 and offers transition modes where a single SSID supports corresponding WPA3 and WPA2 devices. These security improvements should not be noticeable or affect the end-user experience.

If your wireless network uses WPA2 or WPA3 Enterprise authentication verified by a RADIUS server, you need to configure the FortiGate unit to connect to that RADIUS server.

You can also use FortiAuthenticator with FortiGate and FortiAP to provide secure WPA3-Enterprise wireless access. FortiAP and FortiGate handle the WPA3 wireless association, but the EAP-TLS authentication conversation terminates on FortiAuthenticator, which acts as the RADIUS authentication server. For more information on using FortiAuthenticator, refer to WPA3-Enterprise authentication with FortiAuthenticator, FortiAP, and FortiGate in the *FortiAuthenticator Examples*.

**To configure a RADIUS server - GUI:**

**1.** Go to *User & Authentication > RADIUS Servers* and select *Create New*. **2.** Enter a *Name* for the server. This name is used in FortiGate configurations. It is not the actual name of the server. **3.** Select an *Authentication method*. **4.** In *Primary Server* area: **a.** *IP/Name:* Enter the IP address or resolvable FQDN of the RADIUS server. **b.** *Secret*: Enter the password used to connect to the RADIUS server. **5.** Optionally, enter the information for a secondary or backup RADIUS server. **6.** Select *OK*.

**To configure a RADIUS server - CLI:**

Advanced settings for RADIUS servers can be configured in the CLI.

```
config user radius
  edit exampleRADIUS
    set auth-type auto
    set server 10.11.102.100
    set secret *
  next
end
```

You can configure RADSEC over TLS and TCP for 802.1X authentication of wireless clients. For more information, refer to Configuring a RADSEC client in the *FortiOS Administration Guide*.

<!-- page 145 -->

**To implement WPA2 or WPA3 Enterprise security:**

**1.** Apply the RADIUS server you configured to a WPA2 or WPA3 Enterprise SSID. **a.** To configure from the GUI, see Defining a wireless network interface (SSID) on page 51. **b.** To configure from the CLI:

```
config wireless-controller vap
  edit "wifi.fap.01"
    set ssid "FOS_101F_Enterprise"
    set security wpa2-only-enterprise
    set auth radius
    set radius-server "exampleRADIUS"
    set schedule "always"
  next
end
```

To use the RADIUS server for authentication, you can create individual FortiGate user accounts that specify the authentication server instead of a password, and you then add those accounts to a user group. Or, you can add the authentication server to a FortiGate user group, making all accounts on that server members of the user group.

### Creating a wireless user group

Most wireless networks require authenticated access. To enable creation of firewall policies specific to wireless users, you should create at least one wireless user group. You can add or remove users later. There are two types of user group to consider:

- A Firewall user group can contain user accounts stored on the FortiGate unit or external authentication servers such as RADIUS that contain and verify user credentials. For instructions on how to configure locally stored user groups, see Basic wireless network example on page 422.

- A Fortinet single sign-on (FSSO) user group is used for integration with Windows Active Directory or Novell eDirectory. The group can contain Windows or Novell user groups who will be permitted access to the wireless LAN.

### Custom RADIUS NAS-ID

You can configure the RADIUS NAS-ID as a custom ID or the hostname. When deploying a wireless network with WPA-Enterprise and RADIUS authentication, or using the RADIUS MAC authentication feature, FortiGate can use the custom NAS-ID in its Access-Request.

The FortiGate can also push the RADIUS NAS-ID to a managed FortiAP in standalone mode. The FortiAP can then forward the NAS-Identifier value in an Access-Request packet when authenticating a wireless client with a remote RADIUS server.

The FortiAP must run on firmware 7.6.0 or later to receive the NAS-Identifier value from the FortiGate.

<!-- page 146 -->

**Configuring RADIUS NAS-ID CLI:**

```
config user radius
  edit < server >
    set nas-id-type { legacy | custom | hostname }
    set nas-id < custom ID >
  next
end
```

You can configure `nas-id-type` with the following three options:

| `legacy` | NAS-ID value is the value previously used by each daemon. This is the default setting. |
|---|---|
| `custom` | NAS-ID value is customized. Set `nas-id` to enter the custom ID. |
| `hostname` | NAS-ID value is the FortiGate hostname or HA group name if applicable. |

**To create an SSID with WPA2-Enterprise security mode using RADIUS authentication:**

**1.** Configure the SSID:

```
 config wireless-controller vap
  edit "wifi7"
    set ssid "80F_ent_radius"
    set security wpa2-only-enterprise
    set voice-enterprise disable
    set auth radius
    set radius-server "server-55"
    set schedule "always"
  next
end
```

**2.** Configure the RADIUS server:

```
 config user radius
  edit "server-55"
    set server "172.18.56.104"
    set secret ENC *
    set acct-interim-interval 60
    set radius-coa enable
    config accounting-server
      edit 1
        set status enable
        set server "172.18.56.104"
        set secret ENC *
      next
    end
  next
end
```

<!-- page 147 -->
**3.** Set the `nas-id-type`:

```
config user radius
  edit server-55
    set nas-id-type hostname
 next
end
config system global
  set hostname "FortiWiFi-80F-2R"
end
```

**4.** After the station connects to the SSID, check the radius packets to confirm the NAS-Identifier value matches the hostname FortiWiFi-80F-2R:

```
(64) Received Access-Request Id 35 from 172.16.200.254:63111 to 172.16.200.55:1812 length 367
(64)
       User-Name = "tester"
(64)
       NAS-IP-Address = 0.0.0.0
(64)
       NAS-Identifier = "FortiWiFi-80F-2R"
```

**To create a WPA2-Personal SSID using RADIUS MAC authentication:**

**1.** Configure the SSID:

```
config wireless-controller vap
  edit "wifi2"
    set ssid "80F_psk"
    set voice-enterprise disable
    set radius-mac-auth enable
    set radius-mac-auth-server "server-55"
    set passphrase ENC *
    set schedule "always"
  next
end
```

**2.** Set the `nas-id-type`:

```
config user radius
  edit server-55
    set nas-id-type custom
    set nas-id FWF-80F-LR
  next
end
```

**3.** After the station connects to the SSID, check the radius packets to confirm the NAS-Identifier value matches the custom value you configured, "FWF-80F-LR":

```
(87) Received Access-Request Id 3 from 172.16.200.254:62884 to 172.16.200.55:1812 length 228
(87)
       User-Name = "F1-A4-23-75-9F-B1"
(87)
       User-Password = "F1-A4-23-75-9F-B1"
(87)
       Calling-Station-Id = "F1-A4-23-75-9F-B1"
(87)
       NAS-IP-Address = 0.0.0.0
(87)
       NAS-Identifier = "FWF-80F-LR"
```

<!-- page 148 -->
**To configure and push a NAS-ID to a FortiAP in standalone mode:**

**1.** From FortiOS, configure the RADIUS server with a NAS-ID. You can use custom or hostname NAS-IDs.

```
config user radius
  edit "wifi-radius"
    set server "172.16.200.55"
    set secret ENC
    set nas-ip 172.16.200.9
    set nas-id-type custom
    set nas-id "AP-431F"
  next
end
```

**2.** Apply the RADIUS server to an SSID.

```
config wireless-controller vap
  edit "stand-vap"
    set ssid "FOS_101F_Stand_Ent_Radius"
    set security wpa2-only-enterprise
    set auth radius
    set radius-server "wifi-radius"
    set local-standalone enable
    set local-bridging enable
    set schedule "always"
  next
end
```

**3.** When the client connects to the SSID, the NAS-Identifier attribute you configured, *AP-431F*, will be sent in an Access-Request packet.

### Using Filter-ID for RADIUS authentication

You can configure the wireless controller can process the RADIUS Filter-ID attribute during 802.1X authentication. When a client connects to a WPA2-Enterprise SSID, the client sends their credentials and the RADIUS server authenticates the clients. The RADIUS server includes the Filter-ID in the Access-Accept message to the wireless controller. If the Filter-ID value matches an existing user group, the controller can automatically create a WSSO-type firewall authentication entry for that client and apply firewall policies without requiring additional user login steps.

<!-- page 149 -->

**Example Filter-ID attribute configuration:**

This example shows how to configure Filter-ID on a RADIUS server and how to apply firewall policies to the specified corresponding user groups. It also demonstrates how to use a RADIUS CoA to change the Filter-ID and apply different firewall policies to the new user group.

**1.** On the RADIUS server, identify which user account has which Filter-ID. For example, this "`test2`" user account has a Filter-ID of "`group1`".

```
test2
                Cleartext-Password := "123456"
                   Filter-ID = "group1"
```

**2.** Configure the RADIUS server to process the Filter-ID attribute and override user group information.

```
config user radius
  edit "peap"
    set server "172.16.200.55"
    set secret
ENC
    set group-override-attr-type filter-Id
    set radius-coa enable
  next
end
```

**3.** Apply the RADIUS server to a WPA2-Enterprise SSID.

```
config wireless-controller vap
  edit "wifi"
    set ssid "81F_3G_ent"
    set security wpa2-only-enterprise
    set auth radius
    set radius-server "peap"
    set schedule "always"
  next
end
```

**4.** Create two user groups: `group1` and `group2`.

```
config user group
  edit "group1"
next
  edit "group2"
next
end
```

**5.** Create two firewall policies with the source interface of "`wifi`" to an outbound interface, and apply the user groups to each policy. **a.** Create a firewall policy with the `action` set to `allow` and apply "`group1`" to the policy.

```
config firewall policy
  edit 2
    set name "allow-policy"
    set uuid 4c589e1a-c437-51f0-3f1f-4f300c1a2e1b
    set srcintf "wifi"
    set dstintf "wan1"
    set action accept
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set nat enable
    set groups "group1"
  next
end
```

<!-- page 150 -->
**b.** Create a firewall policy with the `action` set to `deny` and apply "`group2`" to the policy.

```
config firewall policy
  edit 4
    set name "deny-policy"
    set uuid 3bf3530a-cae8-51f0-0838-2d9dfa1a79ab
    set srcintf "wifi"
    set dstintf "wan1"
    set action deny
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set logtraffic disable
    set groups "group2"
    set block-notification enable
  next
end
```

**6.** To verify that the firewall policies have been successfully applied, connect a wireless client with the user "`test2`" and verify that "`group1`" is stored in the station list and that a WSSO-type firewall auth session is automatically created.

```
# dia wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=1 rId=2 wlan=wifi vlan_id=0 ip=192.168.2.110 ip6=:: mac=f8:e4:e3:d8:5e:af
vci= host=WiFi-Client-2 user=test2 group=group1 signal=-39 noise=-95 idle=5 bw=8 use=5
chan=140 radio_type=11AX_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no
l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
# diagnose firewall auth list
192.168.2.110, test2
    type: wsso, id: 0, duration: 28, idled: 28
    expire: 272, allow-idle: 300
    flag(110): radius wsso
    server: peap
    packets: in 0 out 0, bytes: in 0 out 0
    group_id: 4
    group_name: group1
```

**7.** Verify that the group that the authorized user belongs to can be updated through the RADIUS CoA.

<!-- page 151 -->

**a.** From the RADIUS server, send a radius-coa request to the FortiGate. For example, change the Filter-ID of the user "`test2`" from "`group1`" to "`group2`".

```
cat coa-group.txt | radclient -x -r 1 172.16.200.113:3799 coa fortinet
Sent CoA-Request Id 168 from 0.0.0.0:33465 to 172.16.200.113:3799 length 35
    User-Name = "test2"
    Filter-Id = "group2"
Received CoA-ACK Id 168 from 172.16.200.113:3799 to 0.0.0.0:0 length 44
    Event-Timestamp = "Nov 26 2025 10:32:26 PST"
    Message-Authenticator = 0x4a6baa582b00edc9e8968af08ffec84e
```

**b.** From the FortiGate, check that the firewall auth session is updated accordingly, and that "`group1`" is changed to "`group2`".

```
# dia firewall auth list
192.168.2.110, test2
    type: wsso, id: 0, duration: 9, idled: 9
    expire: 291, allow-idle: 300
    flag(110): radius wsso
    server: peap
    packets: in 0 out 0, bytes: in 0 out 0
    group_id: 4
    group_name: group2
```

As configured in step 5b, the firewall policy for "`group2`" is set to `deny`, so the wireless traffic of that user is blocked. **8.** In the WiFi-Event log, verify that the newly created "`group2`" is logged under "`Wireless station` `usergroup updated`".

```
date=2025-11-26 time=10:32:26 eventtime=1764181946027732539 tz="-0800" logid="0104043731"
type="event" subtype="wireless" level="notice" vd="root" logdesc="Wireless station usergroup
updated" sn="FW81FDTK23000911" ap="FW81FD-WIFI0" vap="wifi" ssid="81F_3G_ent"
trafficmode="tunnel" radioid=2 user="test2" group="group2" stamac="f8:e4:e3:d8:5e:af"
authserver="peap" srcip=192.168.2.110 channel=52 radioband="802.11ax (5G)" signal=-39 snr=56
security="WPA2 Enterprise" encryption="AES" action="usergroup-updated" reason="Reserved 0"
mpsk="N/A" msg="Client f8:e4:e3:d8:5e:af usergroup updated."
```

## WiFi single sign-on (WSSO) authentication

WSSO is RADIUS-based authentication that passes the user's user group memberships to the FortiGate. For each user, the RADIUS server must provide user group information in the Fortinet-Group-Name attribute. This information is stored in the server's database. After the user authenticates, security policies provide access to network services based on user groups.

**1.** Configure the RADIUS server to return the Fortinet-Group-Name attribute for each user. **2.** Configure the FortiGate to access the RADIUS server, as described in WPA2 and WPA3 Enterprise authentication on page 143. **3.** Create firewall user groups on the FortiGate with the same names as the user groups listed in the RADIUS database. Leave the groups empty.

<!-- page 152 -->

**4.** In the SSID choose WPA2-Enterprise authentication. In the *Authentication* field, select *RADIUS Server* and choose the RADIUS server that you configured. **5.** Create security policies as needed, using user groups (*Source User(s)* field) to control access.

For configuration information see, Configuring WiFi with WSSO using Windows NPS and user groups on page 118.

When a user authenticates by WSSO, the Firewall Users widget (*Dashboard > Users & Device*) shows the authentication method as WSSO.

## Assigning WiFi users to VLANs dynamically

Some enterprise networks use Virtual LANs (VLANs) to separate traffic. In this environment, to extend network access to WiFi users might appear to require multiple SSIDs. But it is possible to automatically assign each user to their appropriate VLAN from a single SSID. This requires RADIUS authentication that passes the appropriate VLAN ID to the FortiGate by RADIUS attributes. Each user's VLAN assignment is stored in the user database of the RADIUS server.

**1.** Configure the RADIUS server to return the following attributes for each user:

- Tunnel-Type (value: "VLAN")

- Tunnel-Medium-Type (value: "IEEE-802")

- Tunnel_Private-Group-Id (value: the VLAN ID for the user's VLAN) **2.** Configure the FortiGate to access the RADIUS server. **3.** Configure the SSID with WPA2-Enterprise authentication. In the *Authentication* field, select *RADIUS Server* and choose the RADIUS server that you will use. **4.** Create VLAN subinterfaces on the SSID interface, one for each VLAN. Set the VLAN ID of each as appropriate. You can do this on the *Network > Interfaces* page. **5.** Enable Dynamic VLAN assignment for the SSID. For example, if the SSID interface is "office", enter:

```
config wireless-controller vap
   edit office
      set dynamic-vlan enable
   end
```

**6.** Create security policies for each VLAN. These policies have a WiFi VLAN subinterface as *Incoming Interface* and allow traffic to flow to whichever *Outgoing Interface* these VLAN users will be allowed to access.

## MAC-based authentication

You can authenticate wireless clients by MAC address. A RADIUS server stores the allowed MAC address for each client and the wireless controller checks the MAC address independently of other authentication methods.

MAC-based authentication must be configured in the CLI. In the following example, MAC-based authentication is added to an existing access point "vap1" to use RADIUS server hq_radius (configured on the FortiGate):

```
config wireless-controller vap
   edit vap1
      set radius-mac-auth enable
      set radius-mac-auth-server hq_radius
   end
```

See also Adding a MAC filter on page 111

<!-- page 153 -->

### Combined MAC and MPSK based authentication

You can also use a combined MAC and MPSK based authentication to authenticate wireless clients against a RADIUS server. Instead of statically storing the MPSK passphrase(s) on the FortiGate, it can be passed from the RADIUS server dynamically when the client MAC is authenticated by the RADIUS server. The resulting passphrase will be cached on the FortiGate for future authentication, with a timeout configured for each VAP.

When a WiFi client attempts to connect to a WPA2-Personal or WPA3-SAE SSID and inputs a password, the user is "registered" to the RADIUS server which stores the client's MAC and generates a passphrase for the user device or group.

If the user connects to the FortiAP SSID, the FortiGate wireless controller will dynamically authenticate the device's MAC address using RADIUS-based MAC authentication.

If authentication is successful, the RADIUS server will return a tunnel-password for that user device or group. If the client-provided passphrase matches this password, it can successfully connect to the SSID and be placed in a VLAN (if specified). The first time a client connects to the SSID, the tunnel password is cached in the RADIUS server as an MPSK SAE password. In subsequent connections, the cached password is retrieved, streamlining the authentication process.

To implement MAC and MPSK based authentication, you must first configure the RADIUS server and MPSK profile. Then you can configure authentication based on how the client connects to the SSID.

**To configure the RADIUS server and MPSK profile:**

**1.** Configure a RADIUS server:

```
config user radius
  edit "peap"
    set server "172.16.200.55"
    set secret ********
  next
end
```

**2.** Configure the MPSK profiles from the GUI or CLI.

- From the GUI: **i.** Go to *System > Feature Visibility* and enable *Advanced Wireless Features*. **ii.** Click *Apply*. **iii.** Go to *WiFi & Switch Controller > Connectivity Profiles > MPSK Profiles* and click *Create new* to create an MPSK profile. **iv.** Enter an MPSK profile *Name* and select a security *Type*. **v.** Under *MPSK group list*, click *Add > Create Group* to create a new MPSK Group. **vi.** Enter your MPSK group and key configurations as needed. **vii.** Click *OK* to save your MPSK profile configurations. **viii.** Go to *WiFi & Switch Controller > SSIDs* and select or create a new SSID. **ix.** Under *Security Mode Settings*, select the *Security mode* and *SAE password* that matches your MPSK profile. **x.** Select the *MPSK profile* you created. **xi.** When you are finished, click *OK*.

- From the CLI:

<!-- page 154 -->

**i.**

```
config wireless-controller mpsk-profile
  edit "wifi.fap.01"
    set ssid "wifi-ssid.fap.01"
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set passphrase ********
            set mpsk-schedules "always"
          next
        end
      next
    end
  next
  edit "wifi.fap.02"
    set ssid "wifi-ssid.fap.02"
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set passphrase ********
            set mpsk-schedules "always"
          next
        end
      next
    end
  next
end
```

**3.** Check that the PMK values from the RADIUS server are cached on the FortiGate:

```
show wireless-controller mpsk-profile
  edit "wifi.fap.01"
    set ssid "wifi-ssid.fap.01"
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set passphrase *****
            set pmk ENC ***
            set mpsk-schedules "always"
          next
        end
      next
    end
  next
  edit "wifi.fap.02"
    set ssid "wifi-ssid.fap.02"
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set passphrase ****
            set pmk ENC ***
            set mpsk-schedules "always"
          next
        end
      next
    end
  next
end
```

<!-- page 155 -->
After you've configured the RADIUS server and MPSK profile, you can configure MAC and MPSK based authentication based on how the client connects to the SSID:

- If the client connects to the SSID in tunnel mode, the MPSK key is cached on the FortiGate.

- If the client connects to the SSID in bridging mode, the MPSK key is cached on the FortiAP.

**To enable the RADIUS MAC Authentication - GUI:**

**1.** Go to *WiFi & Switch Controller > SSIDs*, and click *Create New > SSID* or edit an existing SSID. **2.** In *Security mode*, select *WPA2 Personal*. **3.** Under *Pre-shared Key Mode*, select *Multiple*.

**4.** Enable *RADIUS MAC authentication*. The Authentication timeout field loads. You can change the timer from 1800 to 86400 seconds.

<!-- page 156 -->

**5.** Enable *RADIUS server* and select a server. **6.** When you are finished, click *OK*.

**To configure MAC and MPSK authentication in tunnel mode:**

**1.** Configure the wireless controller VAP, enable `radius-mac-auth`, and select a profile for `mpsk-profile`:

```
config wireless-controller vap
   edit "wifi.fap.01"
      set ssid "wifi-ssid.fap.01"
      set radius-mac-auth enable
      set radius-mac-auth-server "peap"
      set radius-mac-mpsk-auth enable
      set radius-mac-mpsk-timeout 1800
      set schedule "always"
      set mpsk-profile "wifi.fap.01"
   next
end
```

**2.** On the RADIUS server, set a `Tunnel-Password` attribute in the example MAC account "`F8-E4-E3-D8-5E-AF`".

```
F8-E4-E3-D8-5E-AF Cleartext-Password := "F8-E4-E3-D8-5E-AF"
  Tunnel-Type = "VLAN",
  Tunnel-Medium-Type = "IEEE-802",
  Tunnel-Private-Group-Id = 100,
  Tunnel-Password = "111111111111",
  Fortinet-Group-Name = group_mac
```

**3.** Confirm the example client (`MAC:f8:e4:e3:d8:5e:af`) can connect to the SSID using the same `Tunnel-Password` passphrase "`111111111111`".

```
# dia wireless-controller wlac -d sta online
   vf=1 wtp=7 rId=2 wlan=wifi.fap.01 vlan_id=0 ip=10.10.80.2 ip6=:: mac=f8:e4:e3:d8:5e:af vci=
         host=fosqa-PowerEdge-R210 user=F8-E4-E3-D8-5E-AF group=group_mac signal=-33 noise=-95
         idle=3 bw=1 use=6 chan=149 radio_type=11AX_5G security=wpa2_only_personal mpsk=
         encrypt=aes cp_authed=no online=yes mimo=2
rad_mac_auth=allow  age=12
```

**4.** Verify that the RADIUS MPSK can be cached in the FortiGate:

```
# diagnose wpa wpad radius-mac-mpsk wifi-ssid.fap.01
SSID config: SSID(wifi-ssid.fap.01) VAP(wifi.fap.01) refcnt(1)
Total RADIUS MPSK cache count: (1)
   mac-binding: f8:e4:e3:d8:5e:af
   vlan-id: 100
   expiration: 1785 seconds
```

<!-- page 157 -->
**5.** MAC and MPSK based authentication is successfully implemented.

**To configure MAC and MPSK authentication in bridge mode:**

**1.** Configure the wireless controller VAP, enable `radius-mac-mpsk`, and select a profile for`mpsk-profile:`

```
 config wireless-controller vap
   edit "wifi.fap.02"
      set ssid "wifi-ssid.fap.02"
      set radius-mac-auth enable
      set radius-mac-auth-server "peap"
      set radius-mac-mpsk-auth enable
      set radius-mac-mpsk-timeout 1800
      set local-standalone enable
      set local-bridging enable
      set local-authentication enable
      set schedule "always"
      set mpsk-profile "wifi.fap.02"
   next
end
```

**2.** Confirm the example client (MAC:f8:e4:e3:d8:5e:af) can now connect to the above local-standalone SSID using the same `Tunnel-Password` passphrase "`111111111111`".

```
 FortiAP-231F # sta
wlan11 (wifi-ssid.fap.02) client count 1
   MAC:f8:e4:e3:d8:5e:af ip:10.100.100.231 ip_proto:dhcp ip_age:74 host:fosqa-PowerEdge-R210
         vci:
   vlanid:0 Auth:Yes channel:149 rate:48Mbps rssi:65dB idle:11s
   Rx bytes:6095 Tx bytes:1719 Rx rate:87Mbps Tx rate:48Mbps Rx last:11s Tx last:68s
   AssocID:1 Mode:  Normal Flags:1000000b PauseCnt:0
```

**3.** Verify that the RADIUS MPSK can be cached on FortiAP:

```
FortiAP-231F # h_diag radius-mac-mpsk wifi-ssid.fap.02
SSID config: SSID(wifi-ssid.fap.02) VAP(wlan11) refcnt(1)
Total RADIUS MPSK cache count: (1)
   mac-binding: f8:e4:e3:d8:5e:af
   vlan-id: 100
   expiration: 1660 seconds
```

**4.** MAC and MPSK based authentication is successfully implemented.

Because Dynamic VLAN is not configured on each of the VAPs, the cache returned by the RADIUS server and the station statistics show different VLAN IDs. FortiGate does not use the VLAN passed by the RADIUS server, but still caches it.

## User self-registration of MPSKs through FortiGuest

You can enable users to generate Multi Pre-Shared Keys (MPSK) through the FortiGuest self-registration portal. Users can self-register their devices through the portal, receiving a unique pre-shared key (MPSK) bound to their device's MAC address. When they connect to the SSID, FortiGate sends the client's passphrase and MAC

<!-- page 158 -->

address to FortiGuest during the 4-way handshake. Based the FortiGuest response, FortiGate authenticates or de-authenticates the client.

FortiGate can also generate accounting messages and send them to the FortiAP when wireless clients connect to an the SSID through the FortiGuest self-registration portal.

You can also configure FortiGuest with user and group information and configure FortiGate to automatically apply security policies and access levels to those devices based on those FortiGuest credentials (for more information, see Dynamic policy enforcement for FortiGuest MPSK-secured SSIDs on page 451).

**Example Topology**

**To configure a FortiGuest external MPSK server:**

**1.** Configure the external FortiGuest RADIUS server with the FortiGuest server IP. Optionally, you can configure an accounting RADIUS server within it.

```
config user radius
  edit "fortiguest"
    set server "172.16.200.117"
    set secret ENC
    config accounting-server
      edit 1
        set status enable
        set server "172.16.200.55"
        set secret xxxxxxxxx
      next
    end
  next
end
```

**To apply the FortiGuest external MPSK server - GUI:**

**1.** Go to *System > Feature Visibility* and enable *Advanced Wireless Features*. **2.** Click *Apply*. **3.** Go to *WiFi & Switch Controller > Connectivity Profiles > MPSK Profiles* and click *Create new* to create an MPSK profile. **4.** Enter an MPSK profile *Name* and select a security *Type*. **5.** Enable *MPSK external server authentication* and select an *MPSK external server*.

<!-- page 159 -->

**6.** When you are finished, click *OK*.

**To apply the FortiGuest external MPSK server - CLI:**

**1.** Create an MPSK profile, enable MPSK external server authentication, and apply the external server you created.

```
config wireless-controller mpsk-profile
  edit "wifi"
    set mpsk-external-server-auth enable
    set mpsk-external-server "fortiguest"
  next
end
```

**2.** Apply the MPSK profile to a VAP.

```
config wireless-controller vap
  edit "wifi"
    set ssid "FOS_81F_POE_MPSK"
    set schedule "always"
    set mpsk-profile "wifi"
    set dynamic-vlan enable
    set quarantine disable
  next
end
```

<!-- page 160 -->
**To verify external MPSK authentication:**

**1.** Using a wireless client, create a key in the FortiGuest self-registration portal.

- The MAC address of the device is *54:27:1E:B7:4A:95*.

- The PSK key is *12345678*. **2.** Verify that you can connect the wireless client to the SSID using the configured PSK key of *12345678*.

```
# dia wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=4 rId=1 wlan=wifi vlan_id=0 ip=192.168.1.110 ip6=fe80::dc46:a41f:5546:f07f
mac=54:27:1e:b7:4a:95 vci=MSFT 5.0 host=DESKTOP-05HBKE1 user= group= signal=-70 noise=-95
idle=1 bw=0 use=5 chan=11 radio_type=11N security=wpa2_only_personal mpsk= encrypt=aes cp_
authed=no l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=1
                ip6=*fe80::dc46:a41f:5546:f07f,26,
```

**3.** Check the WiFi event log and verify there is a log with the action as *EXT-MPSK-auth-success*, indicating that the 4-way handshake is successful.

```
# exe log display
date=2024-03-13 time=09:02:06 eventtime=1710345725686198360 tz="-0700" logid="0104043657"
type="event" subtype="wireless" level="notice" vd="root" logdesc="Wireless station association
failed" sn="FP433GTY22001147" ap="FP433GTY22001147" vap="wifi" ssid="FOS_QA_Starr_81F_3G_psk"
radioid=1 user="N/A" stamac="54:27:1e:b7:4a:95" signal=-45 snr=50 authserver="N/A" channel=11
security="WPA2 Personal" encryption="AES" action="EXT-MPSK-auth-success" reason="Reserved 0"
msg="External MPSK authentication was successful for client 54:27:1e:b7:4a:95"
```

## Authenticating guest WiFi users

The FortiOS Guest Management feature enables you to easily add guest accounts to your FortiGate unit. These accounts authenticate guest WiFi users for temporary access to a WiFi network managed by a FortiGate unit.

To implement guest access, you need to

**1.** Go to *User & Authentication > User Groups* and create one or more guest user groups. **2.** Go to *User & Authentication > Guest Management* to create guest accounts. You can print the guest account credentials or send them to the user as an email or SMS message.

<!-- page 161 -->

**3.** Go to *WiFi and Switch Controller > SSIDs* and configure your WiFi SSID to use captive portal authentication. Select the guest user group(s) that you created. Guest users can log into the WiFi captive portal with their guest account credentials until the account expires.

## Configuring 802.1X supplicant on LAN

When the FortiAP is connected to a switch port with 802.1x authentication enabled, the FortiAP can be configured to act as a 802.1x supplicant to authenticate against the server using EAP-FAST (PAC-less), EAP-TLS, or EAP-PEAP.

When the port is configured for 802.1x authentication, the switch does not allow any traffic other than 802.1x traffic to pass through the port until the device connected to the port authenticates successfully. Once the authentication is successful, FortiAP packets can pass through the switch port and join the FortiGate.

**To enable 802.1X authentication - GUI:**

**1.** Go to *WiFi & Switch Controller > FortiAP Profiles* and select the profile you want to enable 802.1X authentication on. **2.** Enable *802.1X authentication* and select the authentication method:

- *All*

- *EAP-FAST* (PAC-less)

- *EAP-TLS*

- *EAP-PEAP*

<!-- page 162 -->

**3.** Enter a *Username* and *Password* for authentication. **4.** Click *OK* to save.

**To enable 802.1X authentication on a FortiGate managed FortiAP - CLI:**

```
config wireless-controller wtp-profile
  edit "431F"
    config platform
      set type 431F
      set ddscan enable
    end
    set handoff-sta-thresh 55
    set ap-country CA
    config radio-1
      set band 802.11ax,n,g-only
    end
    config radio-2
      set band 802.11ax-5G
    end
    config radio-3
      set mode monitor
    end
    set wan-port-auth 802.1x
    set wan-port-auth-usrname "tester"
    set wan-port-auth-password ENC ***********
    set wan-port-auth-methods EAP-PEAP
  next
end
```

The default setting for `wan-port-auth` is "`none`" and the default setting for `wan-port-auth-methods` is "`all`"

<!-- page 163 -->

**To enable 802.1X authentication on a FortiAP not managed by FortiGate - CLI:**

```
FortiAP-431F # cfg -a WAN_1X_ENABLE=1
cfg -a WAN_1X_USERID=tester
cfg -a WAN_1X_PASSWD=12345678
cfg -a WAN_1X_METHOD=3
```

| `WAN_1X_ENABLE` | Enable or Disable WAN port 802.1x supplicant: • 0: Disabled • 1: Enabled The default setting is 0. |
|---|---|
| `WAN_1X_USERID` | WAN port 802.1x supplicant user. |
| `WAN_1X_PASSWD` | WAN port 802.1x supplicant password. |
| `WAN_1X_METHOD` | Select an EAP method for the WAN port 802.1x supplicant: • 0: EAP-ALL • 1: EAP-FAST (PAC-less) • 2: EAP-TLS • 3: EAP-PEAP The default setting is 0. |

**To upload certificates via the FortiAP CLI:**

```
cw_diag -c wan1x [<get-ca-cert|get-client-cert|get-private-key> <tftp server IP> <file name>]
FortiAP-431F # cw_diag -c wan1x get-ca-cert 172.16.200.100 ca.cert.pem
Get "ca.cert.pem" from tftp server OK.
```

**To configure FortiAP to download certificates from an EST or SCEP server:**

See Configuring EST and SCEP servers for CA requests on page 236.

**To verify a FortiAP is successfully authenticated from 802.1x radius:**

```
FortiAP-431F # cw_diag -c wan1x
WAN port 802.1x supplicant:
EAP methods : EAP-PEAP
Username : tester
PasswordENC : ************
CA CERT : users
Client CERT : default
Private Key : default
Port Status : Authorized
```

<!-- page 164 -->
### Media Access Control Security

Media Access Control Security (MACsec) is a network protocol that provides authenticity and integrity for the entire Ethernet frame as well as encryption of the Layer 2 data payload. Enabling MACsec on a FortiAP improves communication security of Layer 2 frames passing through wired networks.

Since MACsec is an extension to 802.1X, which provides secure key exchange and mutual authentication for MACsec nodes, FortiAPs must first be configured to pass 802.1X authentication as a supplicant. MACsec can be enabled from the FortiGate or locally on a FortiAP.

- MACsec is only supported on FortiAP G and K-series models.

- Only the MACsec dynamic-CAK model is supported; PSK mode is not supported,

- Due to technical limitations, FortiAP only supports the MACsec policy Confidentiality Offset value of 0 (default for most implementations) or 30. It does not support 50.

### Enabling MACsec on FortiAP

In deployments where all FortiAPs are managed by a FortiGate, you can configure 802.1x and MACsec on the FortiAP profile and the configurations will be pushed to assigned FortiAPs. Then, depending on the switch used in your deployment, configure and apply 802.1x and MACsec on the switch ports to which the FortiAPs connect. The FortiAPs continue to communicate with their managing FortiGate and function as usual.

In deployments where you need to connect a new FortiAP to your network before it is managed by FortiGate, you can pre-configure the FortiAP profiles while also configuring MACsec locally on the FortiAP device. Then, ensure that the switch ports to which the FortiAPs will connect have 802.1x and MACsec configured before connecting the FortiAPs.

If MACsec is enabled on a FortiAP, but the switch port that the FortiAP connects to does not have 802.1x and MACsec enabled, then authentication will fail and the FortiAP will lose network connection.

**To enable MACsec from a FortiAP profile - CLI:**

```
config wireless-controller wtp-profile
  edit <name>
    set wan-port-auth 802.1x
    set wan-port-auth-usrname "tester"
    set wan-port-auth-password ENC *
    set wan-port-auth-methods EAP-PEAP
    set wan-port-auth-macsec enable
  next
end
```

**To enable MACsec locally from a FortiAP - CLI:**

```
FortiAP-233G # cfg -a WAN_1X_ENABLE:=1
cfg -a WAN_1X_USERID:=tester
cfg -a WAN_1X_PASSWD:=*
cfg -a WAN_1X_METHOD:=3
cfg -a WAN_1X_MACSEC_POLICY:=1
```

<!-- page 165 -->
**To verify a FortiAP successfully passes MACsec authentication:**

```
FP233G # cw_diag -c wan1x macsec
participant_idx=0
ckn=972149b46b1ff31c11d3c1d864b0bad9
mi=94a9763a40b2905ba3ec2be9
mn=78974
active=Yes
participant=No
retain=No
live_peers=1
potential_peers=0
is_key_server=No
is_elected=Yes
TX SCI : 74:78:a6:98:dc:28@1
RX SCI : 70:35:09:21:cb:84@2
Cipher : GCM-AES-256
Tx Next PN: 298329
Distributed SAK Received : 1
  Distributed_an : 0
  AN : 0
      tx : InUse
      rx : InUse
  Confidentiality_offset : 30
  replay_protect : 0
  replay_window : 0
```

**To verify a FortiAP is registered in FortiGate with 802.1X and MACsec authentication:**

```
FortiGate-301E (vdom1) # diagnose
                                   wireless-controller
                                                       wlac -c wtp
WTP vd
                     : vdom1, 3-FP233GTF23000132
                                                   MP00
    uuid
                         : 0d96e930-1aaf-51ef-0a3a-315f022a18d7
    mgmt_vlanid
                     : 0
    region code
                       : E
                            invalid
    refcnt
                            : 3 own(1) wtpprof(1) ws(1)
                                                         deleted(no)
    apcfg status
                       : N/A,N/A cfg_ac=0.0.0.0:0 val_ac=0.0.0.0:0 cmds T 0 P 0 U 0 I 0 M 0
    apcfg cmd
details:
    plain_ctl
                        : disabled
    image-dl(wtp,rst): yes,no
    admin
                         : enable
    wtp-profile
                      : cfg(233G) override(disabled) oper(233G)
……….
  SNMP
                     : disabled
  WAN port authentication: 802.1X
  WAN port 802.1x EAP method: EAP-PEAP
  WAN port 802.1x Macsec: enabled
```

<!-- page 166 -->
## Configure NAS-Filter-Rule attribute to set up dACL

You can enable receiving the NAS-Filter-Rule attribute after successful WiFi 802.1X authentication. When a wireless client connects to a WPA2/WPA3 Enterprise SSID and gets authenticated by a RADIUS server, the server sends attributes—including the NAS-Filter-Rule attribute—with an "Access-Accept" message to the FortiGate. The FortiGate then forwards these rules to the FortiAP associated with the wireless client. The FortiAP can set up a dynamic Access Control List (dACL) using these rules, which regulates the wireless client's access to the network.

The NAS-Filter-Rule attribute is only supported by Tunnel and Local Bridging mode SSIDs. It is not supported on Local Standalone mode. The NAS-Filter-Rule attribute is only supported when the security mode is set to WPA2/WPA3 Enterprise with a RADIUS server as the Authentication protocol.

**To enable NAS-Filter-Rule on a VAP - CLI:**

**1.** Create a VAP with `nas-filter-rule` enabled.

```
config wireless-controller vap
  edit "wifi3"
    set ssid "FOS_81F"
    set security wpa2-only-enterprise
    set fast-bss-transition enable
    set auth radius
    set radius-server "peap"
    set nas-filter-rule enable
    set schedule "always"
  next
end
```

**2.** Set up an example user account in the RADIUS server with NAS-Filter-Rules configuring access control.

```
test3
                Cleartext-Password := "123456"
                Tunnel-Type = "VLAN",
                Tunnel-Medium-Type = "IEEE-802",
                Fortinet-Group-Name = "group1",
                Session-Timeout=300,
                Tunnel-Private-Group-Id = 100,
                Termination-Action=1,
                NAS-Filter-Rule = "permit in icmp from assigned to 172.16.200.44/32\000",
                NAS-Filter-Rule += "deny in tcp from assigned to 172.16.200.44/32"
```

<!-- page 167 -->
**3.** Connect a wireless client with the authenticated example user account "test3" to the SSID and verify the NAS-Filter-Rules are sent to the FortiAP. **4.** Verify the wireless client follows the NAS-Filter-Rules. **a.** The wireless client can ping the server 172.16.200.44.

```
root@WiFi-Client-2:/home/wpa-test# ping 172.16.200.44
PING 172.16.200.44 (172.16.200.44) 56(84) bytes of data.
64 bytes from 172.16.200.44: icmp_seq=1 ttl=63 time=57.0 ms
--- 172.16.200.44 ping statistics ---
1 packets transmitted, 1 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 57.013/57.013/57.013/0.000 ms
```

**b.** The wireless client is denied access to the server 172.16.200.44 over HTTP.

```
root@WiFi-Client-2:/home/wpa-test# curl http://172.16.200.44
root@WiFi-Client-2:/home/wpa-test#
```

## RADIUS authentication survivability for 802.1X SSIDs

You can configure the FortiOS wireless controller to locally re-authenticate previously authenticated wireless clients if the RADIUS server becomes unreachable. Wireless clients can reconnect using the same credentials, ensuring minimal service disruptions during server outages. You can set a timeout interval so if the RADIUS server is still unreachable, the client will no longer be authorized.

**To configure RADIUS authentication survivability:**

If the client authentication method is EAP-PEAP, then a RADIUS attribute "Fortinet-AS-Credential-Hash" or Cisco-AVPair = "AS-Credential-Hash=" should be added under the user account on the RADIUS server.

**1.** Configure the RADIUS server.

```
config user radius
  edit "peap"
    set uuid e29b5212-11aa-51f1-8909-db5b5ed8cc22
    set server "172.16.200.55"
    set secret *
  next
end
```

**2.** Import the root CA certificate and server certificate of the RADIUS server.

<!-- page 168 -->

```
config vpn certificate ca
  edit "CA_Cert_1"
    set range global
  next
end
config vpn certificate local
  edit "Radius_Cert"
    set password *
    set range global
  next
end
```

**3.** Under `system global`, select the certificates.

```
config system
global
  set wifi-ca-certificate "CA_Cert_1"
  set wifi-certificate "Radius_Cert"
end
```

**4.** Configure a FortiAP SSID with RADIUS authentication, and enable RADIUS authentication survivability settings:

```
config wireless-controller vap
  edit "wifi2"
    set ssid "FOS_81F_HA_ent_radius"
    set security wpa2-only-enterprise
    set radius-auth-survivability enable
    set radius-auth-surviv-intv 3600
    set auth radius
    set radius-server "peap"
    set schedule "always"
  next
end
```

| `radius-auth-survivability` | Enable/disable RADIUS authentication survivability (default = disable). |
|---|---|
| `radius-auth-surviv-intv` | This option is available only when `radius-auth-survivablility` is enabled. Set the RADIUS authentication survivability cache timeout interval in seconds (3600 - 864000, default = 86400). If the RADIUS server is still unreachable after the timeout interval, the client will no longer be authorized. |

**5.** To verify that settings have been applied, connect a wireless client (in this example, the user is called "test1"), and confirm the client is saved in the RADIUS cache:

- Attributes of "test1":

```
test1
         Cleartext-Password := "123456"
            Tunnel-Type = "VLAN",
            Tunnel-Medium-Type = "IEEE-802",
            Tunnel-Private-Group-Id = 100,
            Fortinet-Group-Name = "group1",
            Fortinet-AS-Credential-Hash= "32ED87BDB5FDC5E9CBA88547376818D4",
            Session-Timeout=300,
            Termination-Action=1
```

<!-- page 169 -->
- Diagnose commands:

```
# diagnose wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=1 rId=2 wlan=wifi2 vlan_id=0 ip=10.20.80.2
ip6=fe80::fae4:e3ff:fed8:5eaf mac=f8:e4:e3:d8:5e:af vci= host= user=test1 group=group1
signal=-45 noise=-95 idle=1 bw=0 use=5 chan=153 radio_type=11AX_5G security=wpa2_only_
enterprise mpsk= encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0
0,0 online=yes mimo=2
                ip6=*fe80::fae4:e3ff:fed8:5eaf,1,
# diagnose wpa wpad radius-auth-surviv-cache FOS_81F_HA_ent_radius
SSID config: SSID(FOS_81F_HA_ent_radius) VAP(wifi2) cache_cnt(1)
    STA=f8:e4:e3:d8:5e:af, expiration 3592, vlan_id 100, vlan_name , eap_type 25, mac_auth
0
         session_timout_set 1, session_timout_intv 300, termination_action 1, acct_
interim_intv 0
         user test1, usergroup_cnt 1, class_cnt 0
```

**6.** Disconnect the RADIUS server and verify that the wireless client can still pass authentication and successfully reconnect:

```
# diagnose test authserver radius peap chap test1 123456
authenticate 'test1' against 'chap' failed, assigned_rad_session_id=21668246929410 session_
timeout=0 secs idle_timeout=0 secs!
# diagnose wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=2 rId=2 wlan=wifi2 vlan_id=0 ip=10.20.80.2 ip6=fe80::fae4:e3ff:fed8:5eaf
mac=f8:e4:e3:d8:5e:af vci= host= user=test1 group=group1 signal=-38 noise=-95 idle=9 bw=0
use=5 chan=48 radio_type=11AX_5G security=wpa2_only_enterprise mpsk= encrypt=aes cp_authed=no
l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 -- 0.0.0.0:0 0,0 online=yes mimo=2
                ip6=*fe80::fae4:e3ff:fed8:5eaf,23,
```

If the RADIUS server is still unreachable after the configured `radius-auth-surviv-intv` timeout, the wireless client will no longer be authorized. Once the RADIUS server is up, the wireless client will be authorized by the RADIUS server again.
