---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless network configuration"
title: "Configuring security"
pages: [66, 128]
---

# Configuring security

<!-- page 66 -->

You can secure access to your wireless network by configuring the following security modes on an SSID:

- Open — Unsecured.

- Wi-Fi Protected Access version 2 (WPA2), WPA2-Personal and WPA2-Enterprise o *WPA2-Personal* – WPA2 is WiFi Protected Access version 2. Users use a pre-shared key (password) to obtain access. o *WPA2-Enterprise* – similar to WPA2-Personal, but is best used for enterprise networks. Each user is separately authenticated by user name and password.

- WPA3 Security on page 74 o WPA3-Enterprise o WPA3-Simultaneous Authentication of Equals (SAE) o WPA3-SAE Transition o Opportunistic Wireless Encryption (OWE) o OWE Transition

- OSU Server — Only Authenticated L2 Encryption Network (OSEN)

- MPSK profiles on page 81 — Multiple pre-shared keys profile.

- Captive portal — Users connect to an open web portal defined in replacement messages. To navigate to any location beyond the web portal, the user must pass FortiGate user authentication.

You can also secure your network by:

- Adding a MAC filter

- Limiting the number of clients that can connect to an SSID

- Enabling multicast enhancement and IGMP Snooping

- Configuring WiFi with WSSO using Windows NPS and user groups on page 118

- Enabling Beacon Protection on page 124

- Configuring the RADIUS Called Station ID setting on page 127

## WPA2 Security

WPA2 security with pre-shared keys (PSK) for authentication is called WPA2-Personal. This can work well for one person or a group of trusted people. But, as the number of users increases, it is difficult to distribute new keys securely and there is increased risk that the key could fall into the wrong hands.

A more secure form of WPA2 security is WPA2-Enterprise. Users each have their own authentication credentials, verified through an authentication server, usually RADIUS. FortiOS can also authenticate WPA2-

<!-- page 67 -->

Enterprise users through its built-in user group functionality. FortiGate user groups can include RADIUS servers and can select users by RADIUS user group. This makes Role-Based Access Control (RBAC) possible.

This section contains the following topics:

- Configuring WPA2-Personal security on page 67

- Configuring WPA2-Enterprise SSID on page 70

By default, WPA2 security encrypts communication using Advanced Encryption Standard (AES). But some older wireless clients support only Temporal Key Integrity Protocol (TKIP). You can change the encryption to TKIP or negotiable TKIP-AES in the CLI. For example, to accommodate clients with either TKIP or AES, enter:

```
config wireless-controller vap
   edit example_wlan
      set security wpa-personal
      set passphrase "hardtoguess"
      set encrypt TKIP-AES
   end
```

### Configuring WPA2-Personal security

WPA2-Personal security setup requires a pre-shared key (PSK) that you provide to clients. You can select between creating a single PSK or batch generating multiple pre-shared keys (MPSK). This section provides configuration instructions for deploying WPA2-Personal SSID with FortiAP. The steps include creating an SSID with a PSK, selecting the SSID for the FortiAP, and creating a policy from the SSID to the Internet.

For information on generating MPSKs, see MPSK profiles on page 81

The following shows a simple network topology:

**To deploy WPA2-Personal SSID to FortiAP units - GUI:**

**1.** Create a WPA2-Personal SSID: **a.** Go to *WiFi and Switch Controller > SSIDs*, select *SSID*, then click *Create New*. **b.** Enter the desired interface name. For *Traffic mode*, select *Tunnel*. **c.** In the *Address > IP/Network Mask* field, enter the IP address. *DHCP Server* is enabled by default. You can modify the DHCP IP address range manually. **d.** In the *SSID* field, enter the desired SSID name. For *Security*, select *WPA2 Personal*. **e.** In the *Pre-Shared Key* field, select *Single* as the pre-shared key mode. **f.** Enter the password. The password must be 8 to 63 characters long. **g.** Click *OK*. **2.** Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-320C and a "FAP320C-default" profile that is applied to the FortiAP-320C. Do one of the following:

<!-- page 68 -->

**a.** Select the SSID by editing the FortiAP: **i.** Go to *WiFi and Switch Controller > Managed FortiAPs*. Select the FortiAP-320C and click *Edit*. **ii.** Ensure that *Managed AP Status* is *Connected*. **iii.** Under *WiFi Setting*, ensure that the configured FortiAP profile is the desired profile, in this case FAP320C-default. Click *Edit entry*. **iv.** To broadcast the SSID from 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to select the Fortinet-PSK SSID. **v.** To broadcast the SSID from 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to select the Fortinet-PSK SSID. **vi.** Click *OK*. **b.** Select the SSID by editing the FortiAP profile: **i.** Go to *WiFi and Switch Controller > FortiAP Profiles*. Select the FAP320C-default profile, then click *Edit*. **ii.** To broadcast the SSID from 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to create the Fortinet-PSK SSID. **iii.** To broadcast the SSID from 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to create the Fortinet-PSK SSID. **iv.** Click *OK*. **3.** Create the SSID-to-Internet firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*, then click *Create New*. **b.** Enter the desired policy name. **c.** From the *Incoming Interface* dropdown list, select the source interface, such as wifi-vap. **d.** From the *Outgoing Interface* dropdown list, select the destination interface, such as wan1. **e.** In the *Source* and *Destination* fields, select all. In the *Service* field, select *ALL*. If desired, you can configure different values for these fields. **f.** Click *OK*.

**To deploy WPA2-Personal SSID to FortiAP units - CLI:**

**1.** Create a WPA2-Personal SSID: **a.** Create a VAP interface named "wifi-vap":

```
config wireless-controller vap
   edit "wifi-vap"
      set ssid "Fortinet-psk"
      set security wpa2-only-personal
      set passphrase "fortinet"
   next
end
```

**b.** Configure an IP address and enable DHCP:

```
config system interface
   edit "wifi-vap"
       set ip 10.10.80.1 255.255.255.0
   next
end
config system dhcp server
   edit 1
      set dns-service default
      set default-gateway 10.10.80.1
      set netmask 255.255.255.0
      set interface "wifi-vap"
      config ip-range
         edit 1
            set start-ip 10.10.80.2
            set end-ip 10.10.80.254
         next
      end
      set timezone-option default
   next
end
```

<!-- page 69 -->
**2.** Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-320C and a "FAP320C-default" profile that is applied to the FortiAP-320C:

```
config wireless-controller wtp
   edit "FP320C3X14000640"
      set admin enable
      set wtp-profile "FAP320C-default"
   next
end
config wireless-controller wtp-profile
   edit "FAP320C-default"
      config radio-1
         set vap-all disable
         set vaps "wifi-vap"
      end
      config radio-2
         set vap-all disable
         set vaps "wifi-vap"
      end
   next
end
```

**3.** Create the SSID-to-Internet firewall policy:

```
config firewall policy
   edit 1
      set name "WiFi to Internet"
      set srcintf "wifi-vap"
      set dstintf "wan1"
      set srcaddr "all"
      set dstaddr "all"
      set action accept
      set schedule "always"
      set service "ALL"
      set fsso disable
      set nat enable
   next
end
```

<!-- page 70 -->
### Configuring WPA2-Enterprise SSID

This section provides configuration instructions for deploying WPA2-Enterprise SSID with FortiAP using either FortiOS user groups or a RADIUS server for authentication. Once you configure your authentication method, the remaining steps include creating an SSID, selecting the SSID for the FortiAP, and creating a policy from the SSID to the Internet.

The following shows the network topology using RADIUS server authentication:

For instructions on how to configure user authentication with locally stored FortiOS user groups, see Basic wireless network example on page 422. Note that authentication with local groups only supports PEAP, not EAP-TLS.

**To configure WPA2-Enterprise SSID to FortiAP units with RADIUS server authentication - GUI:**

**1.** Create a RADIUS server: **a.** Go to *User & Authentication > RADIUS Servers* and click *Create New*. **b.** Enter a *Name* for the server. **c.** Under *Primary Server*, enter the IP address or server name. **d.** In the *Secret* field, enter the secret key used to access the server. **e.** Click *Test Connectivity* to verify the connection with the RADIUS server. **f.** Click *Test User Credentials* to verify that the user account can be authenticated with the RADIUS server. **g.** Optionally, enter the information for a secondary or backup RADIUS server. **h.** Click *OK*. **2.** Create a WPA2-Enterprise SSID: **a.** Go to *WiFi and Switch Controller > SSIDs* and click *Create New > SSID*. **b.** Enter the desired interface name. For *Traffic mode*, select *Tunnel*. **c.** In the *Address > IP/Network Mask* field, enter the IP address. *DHCP Server* is enabled by default. You can modify the DHCP IP address range manually. **d.** In the *SSID* field, enter the desired SSID name. For *Security*, select *WPA2 Enterprise*. **e.** In the *Authentication* field, select *RADIUS Server*. From the dropdown list, select the RADIUS server created in step 1. **f.** Click *OK*.

<!-- page 71 -->

**To configure WPA2-Enterprise SSID to FortiAP units with user group authentication - GUI:**

**1.** Create a user group: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Enter a group name. **c.** For *Type*, select *Firewall*. **d.** For *Remote Groups*, click the + button. In the dropdown list, select the desired RADIUS server. Click *OK*. **e.** Click *OK*. **2.** Create a WPA2-Enterprise SSID: **a.** Go to *WiFi and Switch Controller > SSIDs* and click *Create New > SSID*.. **b.** Enter an interface name. For *Traffic mode*, select *Tunnel*. **c.** In the *Address > IP/Network Mask* field, enter the IP address. *DHCP Server* is enabled by default. You can modify the DHCP IP address range manually. **d.** In the *SSID* field, enter the desired SSID name. For *Security*, select *WPA2 Enterprise*. **e.** In the *Authentication* field, select *Local*. From the dropdown list, select the user group(s) permitted to use the wireless network. **f.** Click *OK*.

**To deploy WPA2-Enterprise SSID to FortiAP units - GUI:**

Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-320C and a "FAP320C-default" profile that is applied to the FortiAP-320C. Do one of the following:

**1.** Select the SSID by editing the FortiAP: **a.** Go to *WiFi & Switch Controller > Managed FortiAPs*. Select the FortiAP-320C and click *Edit*. **b.** Ensure that *Managed AP Status* is *Connected*. **c.** Under *WiFi Setting*, ensure that the configured FortiAP profile is the desired profile, in this case FAP320C-default. Click *Edit entry*. **d.** To broadcast the SSID from 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to select the Fortinet-PSK SSID. **e.** To broadcast the SSID from 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to select the Fortinet-PSK SSID. **f.** Click *OK*. **2.** Select the SSID by editing the FortiAP profile: **a.** Go to *WiFi & Switch Controller > FortiAP Profile*. Select the FAP320C-default profile, then click *Edit*. **b.** To broadcast the SSID from 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to create the Fortinet-PSK SSID. **c.** To broadcast the SSID from 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to create the Fortinet-PSK SSID. **d.** Click *OK*. **3.** Create the SSID-to-Internet firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*, then click *Create New*. **b.** Enter the desired policy name. **c.** From the *Incoming Interface* dropdown list, select the source interface, such as wifi-vap. **d.** From the *Outgoing Interface* dropdown list, select the destination interface, such as wan1.

<!-- page 72 -->

**e.** In the *Source* and *Destination* fields, select all. In the *Service* field, select *ALL*. If desired, you can configure different values for these fields. **f.** Click *OK*.

**To deploy WPA2-Enterprise SSID to FortiAP units - CLI:**

**1.** Configure an authentication method (RADIUS server or user group):

- Create a RADIUS server:

```
config user radius
   edit "wifi-radius"
      set server "172.16.200.55"
      set secret fortinet
   next
end
```

- Create a user group:

```
config user group
   edit "group-radius"
      set member "wifi-radius"
   next
end
```

**2.** Create a WPA2-Enterprise SSID:

- Create an SSID with authentication from the RADIUS server:

```
config wireless-controller vap
   edit "wifi-vap"
      set ssid "Fortinet-Ent-Radius"
      set security wpa2-only-enterprise
      set auth radius
      set radius-server "wifi-radius"
   next
end
```

- Create an SSID with authentication from the user group:

```
config wireless-controller vap
   edit "wifi-vap"
      set ssid "Fortinet-Ent-Radius"
      set security wpa2-only-enterprise
      set auth usergroup
      set usergroup "group-radius"
   next
end
```

**a.** Configure an IP address and enable DHCP:

```
config system interface
   edit "wifi-vap"
       set ip 10.10.80.1 255.255.255.0
   next
end
config system dhcp server
   edit 1
      set dns-service default
      set default-gateway 10.10.80.1
      set netmask 255.255.255.0
      set interface "wifi-vap"
      config ip-range
         edit 1
            set start-ip 10.10.80.2
            set end-ip 10.10.80.254
         next
      end
      set timezone-option default
   next
end
```

<!-- page 73 -->
**3.** Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-320C and a "FAP320C-default" profile that is applied to the FortiAP-320C:

```
config wireless-controller wtp
   edit "FP320C3X14000640"
      set admin enable
      set wtp-profile "FAP320C-default"
   next
end
config wireless-controller wtp-profile
   edit "FAP320C-default"
      config radio-1
         set vap-all disable
         set vaps "wifi-vap"
      end
      config radio-2
         set vap-all disable
         set vaps "wifi-vap"
      end
   next
end
```

**4.** Create the SSID-to-Internet firewall policy:

```
config firewall policy
   edit 1
      set name "WiFi to Internet"
      set srcintf "wifi-vap"
      set dstintf "wan1"
      set srcaddr "all"
      set dstaddr "all"
      set action accept
      set schedule "always"
      set service "ALL"
      set fsso disable
      set nat enable
   next
end
```

<!-- page 74 -->
## WPA3 Security

For full WPA3 support, we recommend you update your FortiGate and FortiAP devices to the latest supported firmware version.

- FortiGate devices running FortiOS 7.0.0 and later.

- FortiAP devices running 6.4.3 and later.

- FortiAP-W2 devices running 6.4.3 and later.

- FortiAP-U devices running 6.2.2 and later. For more precise support information between FortiGate and FortiAP firmware versions, see each model's release notes.

You can configure the following WPA3 security modes:

- WPA3 Enterprise 192-bit

- WPA3 Enterprise Only

- WPA3 Enterprise Transition

- WPA3 Simultaneous Authentication of Equals (SAE)

- WPA3 SAE Transition

- Opportunistic Wireless Encryption (OWE)

- OWE Transition

**To configure WPA3 on an SSID - GUI:**

**1.** Go to *WiFi Controller > SSID*. **2.** Create a new SSID, or edit a current one. **3.** In the *WiFi Settings* section, set the *Security Mode* to a WPA3 option.

**4.** Configure the relevant security settings as needed. If you set the security mode to either *WPA3-SAE* or *WPA3-SAE-Transition*, you can enable Hash-to-Element (H2E) only or Simultaneous Authentication of Equals Public Key (SAE-PK).

- *H2E only*: Use hash-to-element-only mechanism for PWE derivation.

- *SAE-PK*: Enable or disable WPA3 SAE-PK.

<!-- page 75 -->

When SAE-PK authentication option is enabled, the SAE-PK private key is mandatory. The private key can be generated by FortiOS (for information on how to generate the SAE-PK password and private key, see Generating SAE-PK private key and password on page 79) or through a third-party tool. FortiOS will verify the private key and reject invalid input.

**5.** Click *OK*.

### Configuring WPA3 OWE - CLI

**To configure WPA3 OWE only:**

Clients that support WPA3 can connect with this SSID.

```
config wireless-controller vap
    edit "80e_owe"
        set ssid "80e_owe"
        set security owe
        set pmf enable
        set schedule "always"
    next
end
```

**To configure WPA3 OWE Transition:**

Clients connect with normal OPEN or OWE depending on its capability. Clients which support WPA3 connect with OWS standard. Clients which cannot support WPA3 connect with Open SSID.

```
config wireless-controller vap
    edit "80e_open"
        set ssid "80e_open"
        set security open
        set owe-transition enable
        set owe-transition-ssid "wpa3_open"
        set schedule "always"
    next
    edit "wpa3_owe_tr"
        set ssid "wpa3_open"
        set broadcast-ssid disable
        set security owe
        set pmf enable
        set owe-transition enable
        set owe-transition-ssid "80e_open"
        set schedule "always"
    next
end
```

<!-- page 76 -->
### Configuring WPA3 SAE - CLI

**To configure WPA3 SAE:**

Clients that support WPA3 can connect with this SSID.

```
config wireless-controller vap
    edit "80e_sae"
        set ssid "80e_sae"
        set security wpa3-sae
        set pmf enable
        set schedule "always"
        set sae-password ********
    next
end
```

**To configure WPA3 SAE Transition:**

There are two passwords in the SSID. If *passphrase* is used, the client connects with WPA2 PSK. If *sae-* *password* is used, the client connects with WPA3 SAE.

```
config wireless-controller vap
    edit "80e_sae-tr"
        set ssid "80e_sae-transition"
        set security wpa3-sae-transition
        set pmf optional
        set passphrase ********
        set schedule "always"
        set sae-password ********
    next
end
```

**To configure WPA3 SAE and enable H2E only:**

```
config wireless-controller vap
  edit "wifi"
    set ssid "Example_SSID"
    set security wpa3-sae
    set pmf enable
    set sae-h2e-only enable
    set schedule "always"
    set sae-password ENC *
  next
end
```

**To configure WPA3 SAE and enable SAE-PK:**

```
config wireless-controller vap
  edit "wifi"
    set ssid "Example_SSID"
    set security wpa3-sae
    set pmf enable
    set sae-pk enable
    set sae-private-key "*******"
    set sae-password ENC *
    set schedule "always"
  next
end
```

<!-- page 77 -->
**Note:** The private key can be generated by FortiOS (see Generating SAE-PK private key and password on page 79) or through a third-party tool. FortiOS will verify the private key and reject invalid input.

### Configuring WPA3 Enterprise - CLI

When using the following WPA3 Enterprise options, you can select the `auth` type to use either RADIUS authentication or local user authentication. When using RADIUS authentication, you can enable accounting interim updates to integrate with Cisco's Identity Services Engine (ISE).

**To configure WPA3 Enterprise 192-bit:**

By default, this option is not show in the GUI. When you configure this SSID from the CLI, the GUI will list the security option as *WPA3 Enterprise 192-bit.*

Using this option, you can set the security mode to `wpa3-enterprise` to use 192-bit encryption with PMF mandatory.

```
config wireless-controller vap
    edit "80e_wpa3"
        set ssid "80e_wpa3"
        set security wpa3-enterprise
        set pmf enable
        set auth radius
        set radius-server "wifi-radius"
        set schedule "always"
    next
    edit "80e_wpa3_user"
        set ssid "80e_wpa3_user"
        set security wpa3-enterprise
        set pmf enable
        set auth usergroup
        set usergroup "usergroup"
        set schedule "always"
    next
end
```

**To configure WPA3 Enterprise Only:**

Using this option, you can set the security mode to `wpa3-only-enterprise` to use WPA3 Enterprise with PMF mandatory.

<!-- page 78 -->

```
config wireless-controller vap
  edit "wpa3"
    set ssid "wpa3"
    set security wpa3-only-enterprise
    set pmf enable
    set auth radius
    set radius-server "FAC"
    set schedule "always"
  next
end
```

**To configure WPA3 Enterprise Transition:**

Using this option, you can set the security mode to `wpa3-enterprise-transition` to use WPA3 Enterprise with PMF optional. A WPA3-Enterprise STA shall negotiate PMF when associating with an AP using WPA3-Enterprise transition mode.

```
config wireless-controller vap
  edit "wpa3"
    set ssid "wpa3"
    set security wpa3-enterprise-transition
    set pmf optional
    set auth radius
    set radius-server "FAC"
    set schedule "always"
  next
end
```

**To configure WPA3 Enterprise SSID to integrate with Cisco ISE:**

Enable accounting interim updates to integrate with Cisco's ISE session stitching feature. When a wireless client roams between FortiAPs, the FortiGate creates an "Interim-Update" accounting message with the same "Acct-Session-Id" value to avoid interrupting the ISE session.

**1.** Create a RADIUS server with an accounting server:

```
config user radius
  edit "peap"
    set server "172.18.56.104"
      set secret ENC
      set nas-ip 192.168.1.10
      set nas-id-type custom
      set nas-id "FWF-61F-AUTH"
      set acct-interim-interval 300
      set radius-coa enable
      set password-renewal disable
      config accounting-server
        edit 1
          set status enable
          set server "172.18.56.104"
          set secret ENC
      next
    end
  next
end
```

<!-- page 79 -->
**2.** Create a WPA3 Enterprise SSID with the authentication method set to `radius` and the radius server set to the example you previously configured (`peap`).

```
config wireless-controller vap
  edit "wifi4"
    set ssid "FOS_61F_ENT"
    set security wpa3-only-enterprise
    set auth radius
    set radius-server "peap"
    set schedule "always"
  next
end
```

**3.** Enable `roaming-acct-interim-update`.

```
config wireless-controller vap
  edit "wifi4"
    set ssid "FOS_61F_ENT"
    set security wpa3-only-enterprise
    set auth radius
    set radius-server "peap"
    set schedule "always"
    set roaming-acct-interim-update enable
  next
end
```

**4.** Apply this SSID to the FortiAPs you want to roam between.

`roaming-acct-interim-update` can only be enabled when the security mode is set to a WPA2 or WPA3 Enterprise type.

### Generating SAE-PK private key and password

You can use FortiOS to generate an SAE-PK private key and password in for SAE-PK authentication and WPA3 Security configuration with the following CLI command:

```
execute wireless-controller create-sae-pk [SSID] [curve:prime256v1|secp384r1|secp521r1]
```

Once the private key and password are generated, you can then apply them to an SSID with the security mode set to a WPA3-SAE option and SAE-PK authentication enabled.

**To generate a SAE private key and password - CLI:**

**1.** Use the SAE-PK generation command to create a SAE-PK Private Key and password. In this example, the SSID is "*Example_wpa3_sae_pk*" with the curve set to *prime256v1*.

<!-- page 80 -->

```
execute wireless-controller create-sae-pk Example_wpa3_sae_pk prime256v1
```

**2.** The command runs and displays the following:

```
sae_pk_gen ssid Example_wpa3_sae_pk sec 3 curve prime256v1:
Searching for a suitable Modifier M value
12.98%Found a valid hash in 2178339 iterations:
0000006920878369f515848ab8d3047dc106a231c7ddd19e86ea1f2435d31f26
PasswordBase binary data for base32:
b49049e0dabea2b848abc69829f7048d4469c7dde8cf49ba87e486bd31# SAE-PK password/M/private key for
Sec=3.
sae_password=wsie-tyg2-x2r4
pk
=1794539622f6d39bbb54d027997243a1:MHcCAQEEIHLc/EnczHEXZ6hyleMmRb0eJ2mqgWRr4nNtJ5Agqx7goAoGCCqG
SM49AwEHoUQDQgAE+JUkjlb3PjP44JjdmEDCuWaytDVGeyWSBEsKsnNzbnyYD65nNYWqgfcdErBX/apbh7Fe4fo8oQcS6X
sa1m8UIA==
# Longer passwords can be used for improved security at the cost of usability:
# wsie-tyg2-x2rl-qsfs
# wsie-tyg2-x2rl-qsfl-y2mr
# wsie-tyg2-x2rl-qsfl-y2mc-t5yi
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvc6
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvcg-tr6e
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvcg-tr65-5dhj
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvcg-tr65-5dhu-touh
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvcg-tr65-5dhu-touh-4sdz
# wsie-tyg2-x2rl-qsfl-y2mc-t5ye-rvcg-tr65-5dhu-touh-4sdl-2mpz
```

**3.** Copy the *sae-password* and *pk* values.

- *sae-password* is the SAE Password. You can also copy one of the longer passwords instead for improved security.

- *pk* is the SAE Private Key.

**To apply the generated SAE private key and password to an SSID - GUI:**

**1.** Go to *WiFi Controller > SSID* and select the SSID you want to apply the SAE-PK to. **2.** In the *WiFi Settings* section, set the *Security Mode* to a WPA3 option. **3.** In *SAE password*, paste the *sae_password* value you previously generated. **4.** Enable *SAE-PK authentication*. **5.** In *SAE-PK private key*, paste the *pk* value you previously generated.

<!-- page 81 -->

**6.** When you are finished, click *OK*.

**To apply the generated SAE private key and password to an SSID - CLI:**

**1.** From the FortiOS CLI, go to the SSID you want to configure and enter the SAE-PK Private Key and Password values you copied:

```
config wireless-controller vap
  edit "wpa3-test"
    set ssid "Example_wpa3_sae_pk"
    set security wpa3-sae
    set sae-pk enable
    set sae-private-key
"1794539622f6d39bbb54d027997243a1:MHcCAQEEIHLc/EnczHEXZ6hyleMmRb0eJ2mqgWRr4nNtJ5Agqx7goAoGCCqG
SM49AwEHoUQDQgAE+JUkjlb3PjP44JjdmEDCuWaytDVGeyWSBEsKsnNzbnyYD65nNYWqgfcdErBX/apbh7Fe4fo8oQcS6X
sa1m8UIA=="
    set sae-password wsie-tyg2-x2r4
  next
end
```

**2.** After applying the SSID to a FortiAP, confirm the WiFi station can connect.

```
diagnose wireless-controller wlac -d sta online
   vf=0 mpId=0 wtp=3 rId=2 wlan=wpa3-test vlan_id=0 ip=0.0.0.0 ip6=:: mac=f8:e4:e3:d8:5e:af
vci= host= user= group= signal=-9 noise=-89 idle=1 bw=0 use=3 chan=161 radio_type=11AC(wave2)
security=wpa3_sae mpsk= encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 --
0.0.0.0:0 0,0 online=yes mimo=2
```

## MPSK profiles

You can batch generate or import multiple pre-shared keys (MPSK), export MPSK keys to a CSV file, dynamically assign VLANs based on used MPSK, and apply an MPSK schedule in the GUI. MPSK related configurations are managed from the MPSK profile, which is available when you enable Advanced Wireless Features (see Advanced Wireless Features on page 206). MPSK profiles support WPA2-Personal, WPA3-SAE and WPA3-SAE Transition security modes.

<!-- page 82 -->

In the GUI, MPSK key entries are organized in different MPSK groups. An MPSK group can be created manually or imported. When MPSK is enabled, the previous single passphrase is dropped and a dynamic VLAN is automatically enabled.

In the CLI, an `mpsk-profile` is assigned in the VAP settings and MPSK is enabled. The dynamic VLAN is automatically enabled. Only one MPSK profile can be assigned to one VAP at a time.

**To configure an MPSK profile - GUI:**

**1.** Go to *System > Feature Visibility* and enable *Advanced Wireless Features*. **2.** Click *Apply*. **3.** Go to *WiFi & Switch Controller > Connectivity Profiles > MPSK Profiles* and click *Create new* to create an MPSK profile. The New MPSK Profile window loads. **4.** Enter an MPSK profile *Name* and select a security *Type*.

**5.** Under *MPSK group list*, click *Add > Create Group* to create a new MPSK Group. The New MPSK Group window loads. **6.** In the New MPSK Group window, enter an MPSK Group *Name* and click *Add > Create Key* to add a new key.

The New MPSK Key window loads.

<!-- page 83 -->

- If you selected WPA3 SAE or WPA2 Personal as your MPSK Profile security type, the *Type* is automatically set.

- If you selected WPA3 SAE Transition, you can choose between *WPA2 Personal* or *WPA3 SAE* as the MPSK Key security type. **7.** In the New MPSK Key window, enter an MPSK Key *Name, SAE password* or *Pre-shared key*, and *MAC* *address*.

**Note:** If you selected WPA3-SAE Transition, you can create multiple MPSK keys with WPA2 Personal and WPA3 SAE security types. **8.** When you are finished, click *OK* to save your MPSK profile configurations. **9.** Go to *WiFi & Switch Controller > SSIDs* and select or create a new SSID. **10.** Under *Security Mode Settings*, select the *Security mode* and *SAE password* that matches your MPSK profile. **a.** If your security mode is WPA3 SAE: **i.** Under *Pre-shared Key*, enable *MPSK Profile* and then select the WPA3 SAE MPSK profile you configured.

<!-- page 84 -->

**b.** If your security mode is WPA3 SAE Transition or or WPA2 Personal: **i.** In *Mode*, select *Multiple*. **ii.** the *MPSK profile*, select the WPA3 SAE Transition or WPA2 Personal MPSK profile you configured.

<!-- page 85 -->

**11.** When you are finished, click *OK*.

**To configure an MPSK profile with WPA3 SAE security mode - CLI:**

**1.** Create an MPSK profile with WPA3 SAE security mode:

```
config wireless-controller mpsk-profile
  edit "wifi"
    set mpsk-type wpa3-sae
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set key-type wpa3-sae
            set mac f8:e4:e3:d8:5e:af
            set sae-password ENC
          next
        end
      next
    end
  next
end
```

**2.** Apply the MPSK profile to a VAP with the security mode also set to WPA3 SAE:

<!-- page 86 -->

```
config wireless-controller vap
  edit "wifi"
    set ssid "FOS_81F_WPA3_MPSK"
    set security wpa3-sae
    set pmf enable
    set schedule "always"
    set mpsk-profile "wifi"
    set dynamic-vlan enable
    set sae-password ENC
  next
end
```

**To configure an MPSK profile with WPA3 SAE Transition security mode - CLI:**

**1.** Create an MPSK profile with WPA3 SAE Transition security mode:

```
config wireless-controller mpsk-profile
  edit "wifi2"
    set mpsk-type wpa3-sae-transition
    config mpsk-group
      edit "g1"
        config mpsk-key
          edit "p1"
            set key-type wpa2-personal
            set passphrase
                            *
          next
          edit "p2"
            set key-type wpa3-sae
            set mac f8:e4:e3:d8:5e:af
            set sae-password *
          next
        end
      next
    end
  next
end
```

**2.** Apply the MPSK profile to a VAP with the security mode also set to WPA3 SAE:

```
config wireless-controller vap
  edit "wifi2"
    set ssid "FOS_81F_WPA3_Transition"
    set security wpa3-sae-transition
    set pmf optional
    set schedule "always"
    set mpsk-profile "wifi2"
    set dynamic-vlan enable
    set sae-password ENC
  next
end
```

<!-- page 87 -->
**To configure an MPSK profile with WPA2 Personal security mode - CLI:**

**1.** Configure the MPSK profile from the GUI or CLI.

```
config wireless-controller mpsk-profile
  edit "wifi-mpsk"
    config mpsk-group
      edit "group-a"
        set vlan-type fixed-vlan
        set vlan-id 10
        config mpsk-key
          edit "key-a-1"
            set passphrase ENC
            set mpsk-schedules "always"
          next
        end
      next
      edit "group-b"
        set vlan-type fixed-vlan
        set vlan-id 20
        config mpsk-key
          edit "key-b-1"
            set passphrase ENC
            set concurrent-client-limit-type unlimited
            set mpsk-schedules "always"
          next
        end
      next
    end
  next
end
```

**2.** Apply the MPSK profile to a VAP with the security mode also set to WPA2 Personal:

```
config wireless-controller vap
   edit "wifi-mpsk"
      set ssid "wifi-mpsk"
      set local-bridging enable
      set schedule "always"
      set mpsk-profile "wifi-mpsk"
      set dynamic-vlan enable
   next
end
```

**3.** Verify the event log after the WiFi client is connected:

`1: date=2020-07-10 time=16:57:20 logid="0104043573" type="event" subtype="wireless"` `level="notice" vd="root" eventtime=1594425440439070726 tz="-0700" logdesc="Wireless client` `authenticated" sn="FP423E3X16000320" ap="FP423E3X16000320" vap="wifi-mpsk" ssid="wifi-mpsk"` `radioid=2 user="N/A" group="N/A" stamac="3c:2e:ff:83:91:33" srcip=10.0.10.2 channel=144` `radioband="802.11ac" signal=-52 snr=50 security="WPA2 Personal" encryption="AES"` `action="client-authentication" reason="Reserved 0" mpsk="key-a-1" msg="Client` `3c:2e:ff:83:91:33 authenticated."`

<!-- page 88 -->

## Captive Portal security

Captive portal security provides an access point that initially appears open. The wireless client can connect to the AP with no security credentials. The AP responds to the client's first HTTP request with a web page requesting user name and password. Until the user enters valid credentials, no communication beyond the AP is permitted.

The captive portal can be hosted on the FortiGate unit, or on an external authentication server.

This section includes the following topics:

- Captive portal types on page 88

- Configuring a FortiGate captive portal on page 89

- Configuring an external captive portal on page 92

- Configuring MAC Bypass for captive portal on page 95

- Configuring CNA bypass for bridge mode SSIDs on page 95

### Captive portal types

The WiFi captive portal types are available depending on your SSID traffic mode:

| **Name** | **Description** | **Traffic Mode** |
|---|---|---|

> **Available in the GUI and CLI**

| Authentication | Until the user enters valid credentials, no communication beyond the AP is permitted. | Tunnel Bridge |
|---|---|---|
| Disclaimer + Authentication | Immediately after successful authentication, the portal presents the disclaimer page—an acceptable use policy or other legal statement— to which the user must agree before proceeding. | Tunnel |
| Disclaimer Only | The portal presents the disclaimer page—an acceptable use policy or other legal statement—to which the user must agree before proceeding. The authentication page is not presented. | Tunnel |
| Email Collection | The portal presents a page requesting the user’s email address, for the purpose of contacting the person in future. This is often used by businesses who provide free WiFi access to their customers. The authentication page is not presented. To enable Email Collection, go to *System > Feature Visibility*, and enable *Email Collection*, then select *Email Collection* for *Portal Type*. | Tunnel |
| External Authentication | Clients are directed to an external captive portal for authentication. | Bridge |

> **Available in CLI only**

| `cmcc` | Set the portal type to CMCC. | Bridge |
|---|---|---|
| `cmcc-macauth` | Set the portal type to CMCC and MAC authentication. | Bridge |
| **Name** | **Description** | **Traffic Mode** |
| `auth-mac` | When clients are authenticated and their MAC addresses are known, they are redirected to the external captive portal. | Tunnel |
| `external-macauth` | Clients are directed to an external portal for MAC authentication. | Bridge |

<!-- page 89 -->

### Configuring a FortiGate captive portal

The built-in FortiGate captive portal is simpler than an external portal. To configure a captive portal, you need to create an SSID, apply the SSID to the FortiAP, and create a policy from the SSID to the Internet.

The following shows a simple network topology for this recipe:

**To configure a basic WiFi Captive Portal - GUI:**

**1.** Create a local user: **a.** Go to *User & Authentication > User Definition*, then click *Create New*. **b.** In the *Users/Groups Creation Wizard,* select *Local User*, then click *Next*. **c.** Enter the desired values in the *Username* and *Password* fields, then click *Next*. **d.** On the *Contact Info* tab, fill in any information as desired, then click *Next.* You do not need to configure any contact information for the user. **e.** On the *Extra Info* tab, set the *User Account Status* to *Enabled*. **f.** If the desired user group already exists, enable *User Group*, then select the desired user group. **g.** Click *Submit*. **2.** Create a user group: **a.** Go to *User & Authentication > User Definition*, then click *Create New*. **b.** Enter the desired group name. **c.** For *Type*, select *Firewall*. **d.** For *Members*, click the + button. In the dropdown list, select the local user you created in step 1 and click *OK*. **e.** Click *OK*. **3.** Create a captive portal SSID: **a.** Go to *WiFi and Switch Controller > SSIDs*, click *Create New* and select *SSID*. **b.** Enter the desired interface name. **c.** Select a *Traffic mode*. **d.** In the *Address > IP/Network Mask* field, enter the IP address. *DHCP Server* is enabled by default. You can modify the DHCP IP address range manually. **e.** In the *SSID* field, enter the desired SSID name. **f.** Select a *Security mode*.

<!-- page 90 -->

Captive Portal is not supported for WPA/WPA2-Enterprise or WPA3-Enterprise Security modes.

**g.** Enable *Captive Portal* and configure the following:

| **Portal type** | Configure a captive portal type: • *Authentication* • *Disclaimer + Authentication* • *Disclaimer Only* • *Email Collection* To enable Email Collection, go to *System > Feature Visibility*, and enable *Email Collection*, then select *Email Collection* for *Portal* *Type*. • *External Authentication* (Local Bridge Mode only) For information about each portal type, see Captive portal types on page 88. |
|---|---|
| **Authentication portal** | Configure the location of the portal: • *Local* - the portal is hosted on the FortiGate unit. • *External* - enter FQDN or IP address of an external portal. |
| **User groups** | Select permitted user groups or select *Use Groups from Policies*, which permits the groups specified in the security policy. |
| **Exempt sources** | Select exempt lists whose members will not be subject to captive portal authentication. |
| **Exempt** **destinations/services** | Select destinations and services lists whose members will not be subject to captive portal authentication. |
| **Redirect after Captive** **Portal** | Select whether to have authenticated users navigate to their originally requested URL or be redirected to a specific URL. |
| **RADIUS Server** | (Bridge Mode only) Select the RADIUS authentication server you want to authenticate against. |

**h.** Click *OK*. **4.** Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-221E and a "FAP221E-default" profile that is applied to the FortiAP-221E. Do one of the following: **a.** Select the SSID by editing the FortiAP: **i.** Go to *WiFi and Switch Controller > Managed FortiAPs*. Select the FortiAP-221E and click *Edit*. **ii.** Ensure that *Managed AP Status* is *Connected*. **iii.** Under *Wireless Settings*, ensure that the configured FortiAP profile is the desired profile, in this case FAP221E-default. Click *Edit entry*. **iv.** To broadcast the SSID from the 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to select the captive portal SSID you created. **v.** To broadcast the SSID from the 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to select the captive portal SSID you created. **vi.** Click *OK*.

<!-- page 91 -->

**b.** Select the SSID by editing the FortiAP profile: **i.** Go to *WiFi and Switch Controller > FortiAP Profiles*. Select the FAP221E-default profile, then click *Edit*. **ii.** To broadcast the SSID from the 2.4 G radio, scroll to *Radio 1 > SSIDs*. Select *Manual*, then click + to select the captive portal SSID you created. **iii.** To broadcast the SSID from the 5 G radio, scroll to *Radio 2 > SSIDs*. Select *Manual*, then click + to select the captive portal SSID you created. **iv.** Click *OK*. **5.** Create the SSID-to-Internet firewall policy: **a.** Go to *Policy & Objects > Firewall Policy*, then click *Create New*. **b.** Enter the desired policy name. **c.** From the *Incoming Interface* dropdown list, select the source interface, such as wifi-vap. **d.** From the *Outgoing Interface* dropdown list, select the destination interface, such as wan1. **e.** In the *Source* and *Destination* fields, select all. In the *Service* field, select *ALL*. If desired, you can configure different values for these fields. **f.** Click *OK*.

**To deploy captive portal SSID to FortiAP units - CLI:**

**1.** Create a local user:

```
config user local
   edit "local"
      set type password
      set passwd ***
   next
end
```

**2.** Create a user group:

```
config user group
   edit "group-local"
      set member "local"
   next
end
```

**3.** Create a captive portal SSID. You can assign the following `portal-type`:

```
config wireless-controller vap
  edit "wifi-vap"
    set ssid "Fortinet-Captive"
    set security wpa3-sae
    set captive-portal enable
    set portal-type {auth | auth+disclaimer | disclaimer | email-collect}
    set selected-usergroups "group-local"
  next
end
```

**4.** Configure an IP address and enable DHCP:

```
config system interface
   edit "wifi-vap"
       set ip 10.10.80.1 255.255.255.0
   next
end
config system dhcp server
   edit 1
      set dns-service default
      set default-gateway 10.10.80.1
      set netmask 255.255.255.0
      set interface "wifi-vap"
      config ip-range
         edit 1
            set start-ip 10.10.80.2
            set end-ip 10.10.80.254
         next
      end
      set timezone-option default
   next
end
```

<!-- page 92 -->
**5.** Select the SSID on a managed FortiAP. The following configuration is based on a example using a managed FortiAP-221E and a "FAP221E-default" profile that is applied to the FortiAP-221E:

```
config wireless-controller wtp
   edit "FP221E3X14000640"
      set admin enable
      set wtp-profile "FAP221E-default"
   next
end
config wireless-controller wtp-profile
   edit "FAP221E-default"
      config radio-1
         set vap-all manual
         set vaps "wifi-vap"
      end
      config radio-2
         set vap-all manual
         set vaps "wifi-vap"
      end
   next
end
```

**6.** Create the SSID-to-Internet firewall policy:

```
config firewall policy
   edit 1
      set name "WiFi to Internet"
      set srcintf "wifi-vap"
      set dstintf "wan1"
      set srcaddr "all"
      set dstaddr "all"
      set action accept
      set schedule "always"
      set service "ALL"
      set fsso disable
      set nat enable
   next
end
```

### Configuring an external captive portal

An external captive portal is a web page on a web server as opposed to the built-in captive portal on FortiGate. The essential part of the web portal page is a script that gathers the user's logon credentials and sends back to

<!-- page 93 -->

the FortiGate a specifically-formatted POST message. The portal page can also contain links to local information such as legal notices, terms of service and so on. Without authenticating, the user cannot access any other information. This is sometimes called a "walled garden".

On the captive portal page, the user submits credentials, which the script returns to the FortiGate at the URL `https://<FGT_IP>:1000/fgtauth` with data `magic=session_id&username=<username>&password=<password>`. (The magic value was provided in the initial FortiGate request to the web server.)

To ensure that credentials are communicated securely, enable the use of HTTPS for authentication:

```
config user setting
   set auth-secure-http enable
end
```

**To configure an external WiFi Captive Portal in tunnel mode - GUI:**

**1.** Go to *WiFi and Switch Controller > SSIDs.* If the SSID already exists, you can edit the SSID or you can edit the WiFi interface in *Network > Interfaces*. **2.** Select a *Traffic mode*. **3.** In *Security Mode*, select a Security mode. **4.** Enable *Captive Portal*. **5.** Select the *Portal type* you want. **6.** In *Authentication portal*, select *External* and enter the FQDN or IP address of the external portal. Typically, this is the URL of a script. Do *not* include the protocol (`http://` or `https://`) part of the URL. **7.** Configure the other settings as needed. **8.** When you are finished, select *OK*.

**To configure an external WiFi Captive Portal - CLI:**

```
config wireless-controller vap
  edit "wifi-vap"
    set ssid "Fortinet-Captive"
    set security wpa3-sae
    set captive-portal enable
    set external-web "example.com"
    set selected-usergroups "Guest-group"
    set schedule "always"
  next
end
```

**To configure an external WiFi Captive Portal in local bridge mode - CLI:**

For VAPs set to bridge mode, you can upload the captive portal server's certificate to the FortiAP so user authentication is smoother and free of security warnings. You can also add a RADIUS server to authenticate wireless clients connecting to the captive portal SSID.

**1.** (Optional) Create a RADIUS server over TCP or TLS.

```
config user radius
  edit "radius-tls"
    set server "172.18.56.104"
    set secret ENC
    set radius-port 2083
    set transport-protocol tls
    set ca-cert "CA_Cert_2"
    set client-cert "client_cert_1"
    set server-identity-check disable
  next
end
```

<!-- page 94 -->
**2.** Ensure the server certificate includes a Subject Alternative Name (SAN) field, in which either a wildcard hostname or specific hostnames can be added with the same domain, in order to validate the web server itself and the FortiAP POST process. **3.** Upload the self-signed certificate (in this example, *portal_server*) onto the FortiGate: **4.** Create a local bridge captive portal VAP, set the uploaded authentication certificate, and configure the authentication portal address:

```
config wireless-controller vap
  edit "cap-br"
    set ssid "FOS_80F_cap_br_fqdn"
    set external-web "https://cpauth.fortinet.com/portal/index.php"
    set passphrase ENC
    set radius-server "radius-tls"
    set local-bridging enable
    set captive-portal enable
    set portal-type external-auth
    set security-redirect-url "http://www.fortinet.com"
    set auth-cert "portal_server"
    set auth-portal-addr "cppost.fortinet.com"
    set schedule "always"
  next
end
```

- `auth-cert`: Set the uploaded external portal server's certificate.

- `auth-portal-addr`: Set the subsequent post link in the external portal page **Note:** The addresses you configured for `external-web` and `auth-portal-addr` should be added in the *SAN* field of the uploaded certificate *portal_server.* **5.** After the wireless client connects to the SSID, the RADIUS server can authenticate the wireless clients and then they can access the portal page without certificate verification issue.

**To configure an auth-mac portal in tunnel mode - CLI:**

To support a MAC authentication portal (such as Cisco ISE authentication) in tunnel mode, you must set `portal-type` to `auth-mac`.

```
config wireless-controller vap
  edit wifi-cap
    set ssid "fortinet-guest"
    set security wpa3-sae
    set captive-portal enable
    set portal-type auth-mac
    set radius-mac-auth enable
    set radius-mac-auth-server "CISCO_ISE"
    set radius-mac-auth-usergroups "registered"
    set external-web "https://<ISE_Portal>:8443/portal/g?p=123456789"
  next
end
```

<!-- page 95 -->
**To configure an external-macauth portal in bridge mode - CLI:**

To support an external MAC authentication portal (such as Cisco ISE authentication) in bridge mode, you must set `portal-type` to `external-macauth`.

```
config wireless-controller vap
  edit wifi-cap
    set ssid "fortinet-guest"
    set security wpa3-sae
    set captive-portal enable
    set external-web "https://<ISE_Portal>:8443/portal/g?p=jN9z47goOJg75HpaXxV8WZPQgd"
    set radius-mac-auth enable
    set radius-mac-auth-server "ISE"
    set radius-mac-auth-usergroups "AuthorizedGuest"
    set local-bridging enable
    set portal-type external-macauth
    set schedule "always"
  next
end
```

### Configuring MAC Bypass for captive portal

Captive portal security supports `MAC-auth-bypass`. If a client's MAC can be authenticated from local-user or a RADIUS server, then the client can bypass firewall authentication directly.

**To configure MAC bypass for the captive portal SSID - CLI:**

```
config wireless-controller vap
  edit "cap"
    set ssid "fortinet-guest"
    set security wpa3-sae
    set captive-portal enable
    set mac-auth-bypass enable
    set selected-usergroups "group-radius"
  next
end
```

### Configuring CNA bypass for bridge mode SSIDs

By default, when a wireless device connects to a bridge mode captive portal SSID, the device's Captive Network Assistant (CNA) automatically tries to launch a browser to access the captive portal page. However, this

<!-- page 96 -->

behavior may cause issues during captive portal authentication and prevent users from connecting to the network. You can configure a captive portal bypass option so that CNA won't be triggered. Instead, clients can manually open a web browser and access a website to trigger redirection to the captive portal login page.

The FortiAP must be running firmware version 7.6.3 or later to support this feature.

**To enable CNA bypass:**

**1.** From the FortiGate CLI, configure a bridge mode captive portal VAP and enable `captive-network-assistant-bypass`.

```
config wireless-controller vap
  edit "stand-cap"
    set ssid "61F_br_CAP"
    set security open
    set external-web "https://example.com"
    set radius-server "peap"
    set local-bridging enable
    set captive-portal enable
    set captive-network-assistant-bypass enable
    set portal-type external-auth
    set security-redirect-url "http://www.google.com"
    set intra-vap-privacy enable
    set schedule "always"
  next
end
```

**2.** Apply the VAP to a FortiAP profile. When a device connects to the SSID, the user must open a browser and access a website. They will then be redirected to the captive portal page.

### Configuring wildcard address in captive portal walled garden

This topic describes how to add and apply wildcard domain names to the walled garden of captive-portal SSID.

Captive portal SSID supports the walled garden function where WiFi clients can access preconfigured hostnames and addresses that are exempted from portal authentication.

You can configure FQDN entries using wildcard domain names, for example, `*.google.*`, `*.facebook.com`, and so on, so that one entry can have multiple matches.

**Sample topology**

<!-- page 97 -->

This example uses the wildcard address feature in the following ways:

- A tunnel mode captive portal works with the third-party cloud based portal server *cloud4wi.com*.

- Connected wireless clients can access Facebook and Google websites directly even before firewall authentication via FortiGate.

- Connected wireless clients opens the portal page of cloud4wi.com and can access other Internet resources as soon as they pass authentication by FortiGate.

**Sample configuration**

**To create the wildcard FQDN address - GUI:**

**1.** Go to *Policy & Objects > Addresses* and click *Create New > Address*. **2.** In the *New Address* page, enter the address *Name*, for example, `facebook` and `google`. **3.** For *Type*, select *FQDN*. **4.** For *FQDN*, enter a wildcard FQDN name, for example `*.facebook.com` and `*.google.*`. **5.** Click *OK*.

This wildcard FQDN type firewall address is different from entries in *Policy & Objects > Wildcard* *FQDN Addresses* that cannot be used directly in firewall policy source or destination addresses.

**To create a third-party cloud portal server address - GUI:**

**1.** Go to *Policy & Objects > Addresses* and click *Create New > Address*. **2.** In the *New Address* page, enter the address *Name*, for example, `cloud-portal`. **3.** For *Type*, select *FQDN*. **4.** For *FQDN*, enter the FQDN name, for example, `cloud4wi.com`. **5.** Click *OK*.

**To create a captive portal VAP with the third-party cloud portal server - GUI:**

**1.** Go to *WiFi Controller > SSID* and select *Create New > SSID*. **2.** For *Traffic Mode*, select *Tunnel*. **3.** In the *Address* section, enter the *IP/Network Mask*, for example, `10.10.80.1/24`. **4.** Optionally, you can change the DHCP *Address Range* in the *DHCP Server* section. **5.** In the *WiFi Settings* section: **a.** Enter the *SSID* name, for example, `Fortinet-Captive`. **b.** For *Security Mode*, select a Security mode. **Note:** Captive Portal is not supported for WPA/WPA2-Enterprise or WPA3-Enterprise Security modes. **c.** Enable *Captive Portal*. **d.** For *Portal Type*, select *Authentication*. **e.** For *Authentication Portal*, select *External* and enter `cloud4wi.com`. **f.** Click *User Groups* and select the created user group, for example, `group-local`; or click *Create* to create a new user group. **6.** Click *OK*.

<!-- page 98 -->

To support a third-party cloud portal, use one of the following methods.

**To support a third-party cloud portal using Exempt Destinations/Services - GUI:**

**1.** Go to *WiFi Controller > SSID*. **2.** Select the SSID you created, for example, `Fortinet-Captive` and click *Edit*. **3.** In the *WiFi Settings* section, click *Exempt Destinations/Services*. **4.** In the *Select Entries* pane *Address* list, select the wildcard FQDN addresses, for example, `facebook` and `google`, and the cloud portal address, for example, `cloud-portal`. **5.** Still in the *Select Entries* pane, click *Service* and select *HTTP*, *HTTPS*, and *DNS*. **6.** Click *OK*.

**To support a third-party cloud portal using firewall policy - GUI:**

**1.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **2.** Enter the *Name*, for example, *Exempt Service*. **3.** Click *Incoming Interface* and select *wifi-vap*. **4.** Click *Outgoing Interface* and select *wan1*. **5.** Click *Source* and select *all*. **6.** Click *Destination* and select the wildcard FQDN addresses, for example, `facebook` and `google`, and the cloud portal address, for example, `cloud-portal`. **7.** Click *Service* and select *HTTP*, *HTTPS*, and *DNS*. **8.** Click *OK*. **9.** Use CLI commands to enable `captive-portal-exempt`. In this example, the `policy_id` is `2`.

```
config firewall policy
  edit 2
      set captive-portal-exempt enable
  next
end
```

**To create the wildcard FQDN address - CLI:**

```
config firewall address
   edit "facebook"
     set type fqdn
     set fqdn "*.facebook.com"
                                <-- New support for "*" in fqdn address
   next
   edit "google"
     set type fqdn
     set fqdn "*.google.*"
                                <-- New support for "*" in fqdn address
   next
end
```

<!-- page 99 -->
**To create a third-party cloud portal server address - CLI:**

```
config firewall address
   edit "cloud-portal"
     set type fqdn
     set fqdn "cloud4wi.com"
   next
end
```

**To create a tunnel mode captive portal VAP with the third-party cloud portal server - CLI:**

```
config wireless-controller vap
    edit "wifi-vap"
        set ssid "Fortinet-Captive"
        set security wpa3-sae
        set captive-portal enable
        set external-web "cloud4wi.com"
        set selected-usergroups "group-local"
        set intra-vap-privacy enable
    next
end
```

**To create security-exempt-list and select it in vap - CLI:**

```
config user security-exempt-list
    edit "wifi-vap-exempt-list"
        config rule
            edit 1
                set dstaddr "facebook" "google" "cloud-portal"
                set service "HTTP" "HTTPS" "DNS"
            next
        end
end
config wireless-controller vap
    edit "wifi-vap"
        set security-exempt-list "wifi-vap-exempt-list"
    next
end
```

**To create a captive-portal-exempt firewall policy and move it before the regular outgoing policy -CLI:**

```
config firewall policy
    edit 2
        set name "Exempt Service"
        set srcintf "wifi-vap"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "cloud-portal" "facebook" "google"
        set action accept
        set schedule "always"
        set service "DNS" "HTTP" "HTTPS"
        set captive-portal-exempt enable
        set nat enable
    next
    edit 1
        set name "outgoing"
        set srcintf "wifi-vap"
        set dstintf "wan1"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat enable
    next
    move 2 before 1
end
```

<!-- page 100 -->
Although `destination-hostname-visibility` is enabled by default, ensure this setting is enabled so that FQDN addresses can be resolved.

**To enable destination-hostname-visibility**

```
config system network-visibility
    set destination-hostname-visibility enable
end
```

### Captive portal authentication when bridged via software switch

When a tunnel mode SSID or a VLAN sub-interface of an SSID is bridged with other interfaces via a software switch, you must set the `intra-switch-policy` to `explicit` when the switch interface is created in order to enable captive portal authentication.

When configuring a bridge mode SSID, you do not need to enable Captive Portal.

**To configure captive portal authentication on an SSID or VLAN sub-interface:**

**1.** Configure the local user:

```
config user local
    edit "user1"
        set passwd *********
    next
end
```

<!-- page 101 -->
**2.** Configure the user group:

```
config user group
    edit "wifi-group"
        set member "user1"
    next
end
```

**3.** Configure the VAP:

```
config wireless-controller vap
    edit "test-captive"
        set ssid "test-captive"
        set security wpa3-sae
        set captive-portal enable
        set portal-type auth+disclaimer
        set selected-usergroups "wifi-group"
        set schedule "always"
    next
end
```

**4.** Create a software switch interface consisting of a tunnel VAP with captive portal security and a physical interface (port7):

```
config system switch-interface
    edit "test-ssw"
        set vdom "vdom1"
        set member "port7" "test-captive"
        set intra-switch-policy explicit
    next
end
```

**5.** Create the firewall policy:

```
config firewall policy
    edit 1
        set srcintf "test-captive" "port7"
        set dstintf "port7" "test-captive"
        set srcaddr "all"
        set dstaddr "all"
        set action accept
        set schedule "always"
        set service "ALL"
        set nat disable
    next
end
```

**6.** Connect the external DHCP server to the physical interface. **7.** Connect a WiFi client to the tunnel VAP. The client will get an IP assignment from the DHCP server and pass the captive portal authentication.

<!-- page 102 -->

**8.** Verify the authenticated firewall users list:

```
# diagnose firewall auth
list
10.100.250.250, u1
    src_mac: fc:d8:d0:9a:8b:85
    type: fw, id: 0, duration: 29, idled: 12
    expire: 288, allow-idle: 300
    flag(100): wsso
    packets: in 229 out 162, bytes: in 192440 out 22887
    user_id: 16777218
    group_id: 2
    group_name: wifi
----- 1 listed, 0 filtered ------
```

### Captive portal authentication using SAML credentials

When a SAML user has been configured on the FortiGate, a user group containing this SAML user can be applied to a captive portal in a wireless tunnel mode SSID. You can configure both a captive portal exempt firewall policy to allow wireless clients to contact the SAML IDP and a firewall policy with the SAML user group applied to allow authenticated traffic. When wireless clients connect to the SSID, they will be redirected to a login page for wireless authentication using SAML.

**To configure SAML Authentication - GUI:**

**1.** Create a SAML server on a FortiGate: **a.** Go to *User & Authentication > Single Sign-On* and click *Create new*. **b.** Enter a *Name* for the SAML server (*saml-fac*) and configure the Service Provider and Identity Provider information. By default, the captive portal IP address is the FortiGate interface IP address of the SSID to which clients are connecting. The default authentication HTTPS port for Captive portal connection is 1003.

<!-- page 103 -->

**c.** When you are finished, click *OK*. **2.** Create a user group with members as the SAML server you created: **a.** Go to *User & Authentication > User Groups* and click *Create New*. **b.** Enter a *Name* for the group *(saml_grp*). **c.** In the *Remote Groups* table, click *Add*. **d.** In the *Remove Server* dropdown, select the SAML server you created (*saml-fac*) and click *OK*.

<!-- page 104 -->

**3.** Select the user group in a Captive portal VAP: **a.** Go to *WiFi & Switch Controller > SSIDs* and click *Create New > SSID*. **b.** Enter an *SSID* name (*_CAP_SAML*). **c.** Ensure that *Traffic mode* is set to *Tunnel*. **d.** Under *Security Mode Settings*, enable the *Captive Portal*. **e.** In *User groups*, select the group you created (*saml_grp*).

<!-- page 105 -->

**f.** Configure other settings as needed. **g.** When you are finished, click *OK*. **4.** Create a firewall policy with `captive-portal-exempt` enabled to ensure wireless clients can access the SAML server without authentication: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following:

| Incoming Interface | Select the captive portal VAP (*_* *CAL_SAML*). |
|---|---|
| Source | *all* |
| Destination | Select the saml server. |
| Action | *ACCEPT* |

**c.** Configure other settings as needed. **d.** When you are finished, click *OK*. **e.** You can only configure `captive-portal-exempt` from the CLI:

```
config firewall policy
 edit 8
   set captive-portal-exempt enable
 end
```

<!-- page 106 -->
**5.** Create a policy to let wireless clients access the outbound after passing authentication: **a.** Go to *Policy & Objects > Firewall Policy* and click *Create New*. **b.** Configure the following:

| Incoming Interface | Select the captive portal VAP (*_CAL_* *SAML*). |
|---|---|
| Source | *all* Select the SAML user group (*saml_grp*) |
| Destination | *all* |
| Action | *ACCEPT* |

**c.** Configure other settings as needed. **d.** When you are finished, click *OK*. When a wireless client connects to the SSID, it is redirected to the SAML login portal page. After the client submits the correct credentials, it can access the internet.

**To configure SAML Authentication - CLI:**

**1.** Create a SAML server on a FortiGate:

```
config user saml
  edit "saml-fac"
    set entity-id "http://10.40.80.1:1003/saml/metadata/"
    set single-sign-on-url "https://10.40.80.1:1003/saml/login/"
    set single-logout-url "https://10.40.80.1:1003/saml/logout/"
    set idp-entity-id "http://172.18.58.93:443/saml-idp/wifiqa1234/metadata/"
    set idp-single-sign-on-url "https://172.18.58.93:443/saml-idp/wifiqa1234/login/"
    set idp-single-logout-url "https://172.18.58.93:443/saml-idp/wifiqa1234/logout/"
    set idp-cert "REMOTE_Cert_2"
    set user-name "username"
    set group-name "group"
    set digest-method sha1
  next
end
```

<!-- page 107 -->
By default, the captive portal IP address is the FortiGate interface IP address of the SSID to which clients are connecting. The default authentication HTTPS port for Captive portal connection is 1003. **2.** Create a user group with members as the SAML server you created:

```
config user group
  edit "saml_grp"
    set member "saml-fac"
  next
end
```

**3.** Select the user group in a Captive portal VAP:

```
config wireless-controller vap
  edit "wifi4"
    set ssid "_CAP_SAML"
    set security wpa3-sae
    set captive-portal enable
    set selected-usergroups "saml_grp"
    set security-exempt-list "wifi4-exempt-list"
    set security-redirect-url "http://www.example.com"
    set schedule "always"
  next
```

**4.** Create two policies from VAP to outbound:

- One policy with `captive-portal-exempt` enabled to ensure wireless clients can access the SAML server without authentication (the firewall policy ID is 8, the name is "*exempt*").

```
config firewall policy
  edit 8
    set name "exempt"
    set uuid d8f2b572-b2fa-51ec-d3ad-3110a44be109
    set srcintf "wifi4"
    set dstintf "wan1"
    set action accept
    set srcaddr "all"
    set dstaddr "saml_IdP_IP"
    set schedule "always"
    set service "ALL"
    set logtraffic all
    set nat enable
    set comments "Exempt policy"
    set captive-portal-exempt enable
  next
end
```

<!-- page 108 -->
- One policy is a regular policy that lets wireless clients access the outbound after passing authentication (the firewall policy ID 6, and the name is "*cap2*").

```
config firewall policy
  edit 6
    set name "cap2"
    set uuid 3a4f1518-7b57-55dc-f5kf-21748a5ch415
    set srcintf "wifi4"
    set dstintf "wan1"
    set action accept
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set logtraffic all
    set nat enable
    set groups "saml_grp"
  next
end
```

When a wireless client connects to the SSID, it is redirected to the SAML login portal page. After the client submits the correct credentials, it can access the internet.

### Configure dynamic redirect URLs from Cisco ISE

FortiOS WiFi controller supports dynamic redirect URLs from Cisco Identity Services Engine (ISE). When enabled, clients are redirected to a customized or session-specific portal pages for authentication without requiring manual URL input.

When a wireless client connects to a captive portal SSID integrated with a Cisco ISE server, the FortiOS wireless controller can redirect the client to a dynamic portal URL specified in the RADIUS Access-Accept message. This URL is provided through the "Fortinet-Captive-Portal-URL" RADIUS attribute when `captive-portal-dynamic-redirect-url` is enabled. This CLI option can be enabled in a tunnel mode captive portal VAP when the portal-type is set to `auth-mac`:

```
config wireless-controller vap
  edit <name>
    set captive-portal enable
    set portal-type auth-mac
    set captive-portal-dynamic-redirect-url [enable | disable]
  next
end
```

| `captive-portal-dynamic-` `redirect-url` | Enable/disable captive portal dynamic redirect URL (default = disable). |
|---|---|

<!-- page 109 -->

**To configure dynamic redirect URLs from Cisco ISE:**

**1.** Configure the Cisco ISE server with a Fortinet Authorization Profile. **Note:** For information about configuring Cisco ISE, refer to the Cisco ISE documentation. **a.** In Cisco ISE, navigate to *Dictionaries > System > RADIUS > RADIUS Vendors > Fortinet* and add the RADIUS attribute *Fortinet-Captive-Portal-URL" (id: 27)*. **b.** Go to *Policy > Policy Elements > Authorization > Authorization Profiles* and create a *FTNT-Guest-* *Redirection* Authorization Profile. **c.** Under *Advanced Attributes Settings*, add the *Fortinet-Captive-Portal-URL* attribute with the value from the *Self-Registered Guest Portal (default)* setting. **d.** Go to *Policy Set > Default > Authorization Policy* and select the *FTNT-Guest-Redirection* Authorization Profile you configured. **e.** When you are finished, click *Save*. **2.** Configure the FortiOS to use the Cisco ISE server. **a.** Create a RADIUS server to the remote Cisco ISE server:

```
config user radius
  edit "ISE-152"
    set server "172.30.60.152"
    set secret ENC
    set radius-coa enable
  next
end
```

**b.** Create two user groups: one for unauthorized users, and one for authorized users.

```
config user group
  edit "unregistered"
    set member "ISE-152"
    config match
      edit 1
        set server-name "ISE-152"
        set group-name "unregistered"
      next
    end
  next
  edit "AuthorizedGuest"
    set member "ISE-152"
    config match
      edit 1
        set server-name "ISE-152"
        set group-name "AuthorizedGuest"
      next
    end
  next
end
```

**c.** Create a tunnel-mode captive portal VAP using the Cisco ISE address, and enable `captive-portal-dynamic-redirect-url`.

<!-- page 110 -->

```
config wireless-controller vap
  edit "ISE-CWP"
    set ssid "ISE-CWP"
    set security wpa-personal
    set external-web "https://172.30.60.152:8443/portal/g?p=XO8mXJ9WqmpMWFQqEKko4mX18q"
    set radius-mac-auth enable
    set radius-mac-auth-server "ISE-152"
    set radius-mac-auth-usergroups "AuthorizedGuest"
    set passphrase *
    set captive-portal enable
    set portal-type auth-mac
    set captive-portal-dynamic-redirect-url enable
    set schedule "always"
next
end
```

**d.** Create two firewall policies to ensure the connected wireless clients can access the portal server and the Internet if they pass authentication.

```
config firewall policy
  edit 11
    set name "unregistered Guests to ISE Portal"
    set uuid 582440b6-4ddb-51ee-4674-92d87a9c84ce
    set srcintf "ISE-CWP"
    set dstintf "port1"
    set action accept
    set srcaddr "all"
    set dstaddr "ISE-152"
    set schedule "always"
    set service "ALL"
    set nat enable
    set timeout-send-rst enable
    set captive-portal-exempt enable
  next
  edit 12
    set name "AuthorizedGuest users to internet"
    set uuid b499c910-4ddb-51ee-b1c0-a036a863b8d8
    set srcintf "ISE-CWP"
    set dstintf "port1"
    set action accept
    set srcaddr "all"
    set dstaddr "all"
    set schedule "always"
    set service "ALL"
    set nat enable
    set groups "AuthorizedGuest"
    set timeout-send-rst enable
  next
end
```

<!-- page 111 -->
**To verify Cisco ISE captive portal setup:**

**1.** Connect a wireless device to the SSID, and then verify that the client can pass RADIUS-MAC-Authentication first and are assigned to the *unregistered* user group.

```
# diagnose wireless-controller wlac -d sta online
 ? vf=0 mpId=10 wtp=1 rId=2 wlan=ISE-CWP vlan_id=0 ip=10.6.131.2 ip6=fe80::1c20:6e17:fcae:18e6
mac=18:65:90:cb:de:5b vci= host=Offload-MAC-2 user=18-65-90-CB-DE-5B group=unregistered
signal=-53 noise=-95 idle=126 bw=0 use=5 chan=36 radio_type=11AC_5G security=wpa_wpa2_
personal+captive mpsk= encrypt=aes cp_authed=no l3r=1,0 G=0.0.0.0:0,0.0.1.0:0-0-0 -- 0.0.0.0:0
0,0 online=yes mimo=3
ip6=*fe80::1c20:6e17:fcae:18e6,21,
                         rad_mac_auth=allow
                                             age=268
```

The wireless client is directed to the Cisco ISE captive portal page. **2.** After the client logs in with the correct credentials, they are assigned to the *AuthorizedGuest* group and can pass traffic to the Internet.

```
# diagnose wireless-controller wlac -d sta online
  vf=0 mpId=10 wtp=1 rId=2 wlan=ISE-CWP vlan_id=0 ip=10.6.131.2 ip6=fe80::1c20:6e17:fcae:18e6
mac=18:65:90:cb:de:5b vci= host=Offload-MAC-2 user=18-65-90-CB-DE-5B group= AuthorizedGuest
signal=-52 noise=-95 idle=18 bw=0 use=5 chan=36 radio_type=11AC_5G security=wpa_wpa2_
personal+captive mpsk= encrypt=aes cp_authed=yes l3r=1,0 G=0.0.0.0:0,0.0.0.0:0-0-0 --
0.0.0.0:0 0,0 online=yes mimo=3
ip6=*fe80::1c20:6e17:fcae:18e6,22,
                         rad_mac_auth=allow  age=3322
# diagnose firewall auth list
10.6.131.2, 18-65-90-CB-DE-5B
        src_mac: 18:65:90:cb:de:5b
        type: wsso, id: 0, duration: 89, idled: 71
        expire: 229, allow-idle: 300
        flag(10): radius
        server: ISE-152
        packets: in 191 out 187, bytes: in 79750 out 47445
        group_id: 3
        group_name: AuthorizedGuest
----- 1 listed, 0 filtered ------
```

## Adding a MAC filter

On each SSID or FortiAP, you can create a MAC address filter list to either permit or exclude a list of clients identified by their MAC addresses.

<!-- page 112 -->

This is not the most secure method as someone seeking unauthorized access to your network can obtain MAC addresses from wireless traffic and use them to impersonate legitimate users. A MAC filter list should only be used in conjunction with other security measures such as encryption.

**To create and apply a MAC address filter - GUI:**

**1.** Go to *Policy & Objects > Addresses* and select *Address > Create New*. **2.** Name the address and set the *Type* as *Device (MAC Address)*. **3.** Enter the *MAC address(es)* you want to filter.

**4.** When you are finished, click *OK*. **5.** Go to *Policy & Objects > Addresses* and select *Address Group > Create New*. **6.** Name the address group **7.** Click *Members* and select the address you created earlier.

The address group in the SSID can only contain firewall address entries that are MAC types.

**8.** When you are finished, click *OK*.

<!-- page 113 -->

**9.** Go to *WiFi & Switch Controller > SSIDs* and select the SSID you want to apply the filter to. **10.** Locate *Client MAC Address Filtering* and select an *Address group policy*:

- *Disable*: Disable MAC address filtering policy for MAC addresses that are in the address group. This is the default.

- *Allow*: Permit clients with MAC addresses that are in the address group.

- *Deny*: Deny clients with MAC addresses that are in the address group. **11.** Select the *Address group* you created.

**12.** When you are finished, click *OK*. The SSID now accepts or denies the address group you configured.

**To create and apply a MAC address filter - CLI:**

**1.** Create the firewall address entry and set the `type` to `mac`:

```
 config firewall address
  edit "client-1"
    set uuid f35b2080-a199-51ec-7d97-00495859217e
    set type mac
    set macaddr "f8:e4:e3:d8:5e:af"
  next
end
```

**2.** Create a firewall address group and select the address entry you just created.

```
 config firewall addrgrp
  edit "mac-group"
    set uuid 26260750-a19a-51ec-b054-b385dab00c07
    set member "client-1"
  next
end
```

**3.** Under wireless VAP interface, the `address-group-policy` option controls the MAC filter function.

The address group in the VAP can only contain firewall address entries that are MAC types.

- To allow the connection, select the created `address-group` and set the `address-group-policy` to `allow`:

```
config wireless-controller vap
  edit "wifi.fap.01"
    set ssid "ExampleSSID"
    set passphrase ENC *
    set schedule "always"
    set address-group "mac-group"
    set address-group-policy allow
  next
end
```

<!-- page 114 -->
- To deny the connection, select the created `address-group` and set the `address-group-policy` to `deny`:

```
config wireless-controller vap
    edit "wifi.fap.02"
        set ssid "ExampleSSID"
        set passphrase ENC *
        set schedule "always"
        set address-group "mac-group"
        set address-group-policy deny
    next
end
```

## Limiting the number of clients

You might want to prevent overloading of your access point by limiting the number of clients who can associate with it at the same time. Limits can be applied per SSID, per AP, or per radio.

**To limit the number of clients per SSID - GUI:**

**1.** Go to *WiFi and Switch Controller > SSIDs* and edit your SSID. **2.** Turn on *Maximum Clients* and enter the maximum number of clients in *Limit Concurrent WiFi Clients*.

**To limit the number of clients per AP- GUI:**

To access this setting from the GUI, you must enable Advanced Wireless Features (see Advanced Wireless Features on page 206).

**1.** Once you enable Advanced Wireless Features, navigate to *WiFi & Switch Controller > Operation Profiles >* *FortiAP Profiles*. **2.** Select the profile you want to limit clients on. **3.** Under *Advanced Settings > Maximum client count*, enter the maximum number of clients you want to allow. **4.** When you are finished, click *OK*.

**To limit the number of clients per AP- CLI:**

Edit the wtp-profile (FortiAP profile):

```
config wireless-controller wtp-profile
   edit "FAP221C-default"
      set max-clients 30
   end
```

<!-- page 115 -->
**To limit the number of clients per radio - CLI:**

Edit the wtp-profile (FortiAP profile), like this:

```
config wireless-controller wtp-profile
   edit "FAP221C-default"
      config radio-1
         set max-clients 10
      end
      config radio-2
         set max-clients 30
      end
   end
```

## Enabling multicast enhancement

FortiOS can translate multicast traffic into unicast traffic to send to clients, maintaining its own multicast client through Internet Group Management Protocol (IGMP) snooping. You can configure this in the CLI:

```
config wireless-controller vap
   edit example_wlan
      set multicast-enhance enable
      set me-disable-thresh 32
   end
```

If the number of clients on the SSID is larger than `me-disable-thresh`, multicast enhancement is disabled.

### Enabling IGMP Snooping

IGMP snooping on SSID can prevent WiFi clients and hosts from receiving traffic for a multicast group they have not explicitly joined. Upon detecting clients' multicast group IDs, FortiAPs join the corresponding multicast groups and the controller sends multicast packets to only CAPWAP multicast groups. Thus, the controller can prune multicast traffic from managed APs that do not contain a multicast listener (an IGMP client).

**To configure IGMP snooping- GUI:**

To enable IGMP snooping from the GUI, you must enable Advanced Wireless Features (see Advanced Wireless Features on page 206).

**1.** Once you enable Advanced Wireless Features, navigate to *WiFi & Switch Controller > SSIDs* and select the SSID you want to enable IGMP snooping on. **2.** Under *Advanced Settings*, locate *IGMP Snooping* and select if you want to enable or disable it. **3.** When you are finished, click *OK*.

**To configure IGMP snooping- CLI:**

```
config wireless-controller vap
   edit example_wlan
      set igmp-snooping {enable | disable}
   next
end
```

<!-- page 116 -->
**To debug IGMP snooping:**

```
diagnose wireless-controller wlac -c vap-mcgrp
```

## Replacing WiFi certificate

You can replace the built-in WiFi certificate with one you upload.

These instruction apply to FortiWiFi devices using internal WiFi radios and FortiGate/FortiWiFi devices configured as WiFi Controllers that are managing FortiAP devices, and have WiFi clients that are connected to WPA2-Enterprise SSID and authenticated with local user groups.

On FortiOS, the built-in *Fortinet_Wifi* certificate is a publicly signed certificate that is only used in WPA2-Enterprise SSIDs with local user-group authentication. The default WiFi certificate configuration is:

```
config system global
    set wifi-ca-certificate "Fortinet_Wifi_CA"
    set wifi-certificate "Fortinet_Wifi"
end
```

Consider the following factors:

- The *Fortinet_Wifi* certificate is issued to *Fortinet Inc.* with common name (CN) *auth-cert.fortinet.com*. If a company or organization requires their own CN in their WiFi deployment, they must replace it with their own certificate.

- The *Fortinet_Wifi* certificate has an expiry date. When it expires, it must be renewed or replaced with a new certificate.

**To replace a WiFi certificate:**

**1.** Get new certificate files, including a root CA certificate, a certificate signed by the CA, and the corresponding private key file. You can purchase a publicly signed certificate from a commercial certificate service provider or generate a self-signed certificate. **2.** Import the new certificate files into FortiOS: **a.** In FortiGate, go to *System > Certificates*. You may need to enable *Certificates* from *System > Feature Visibility*. If VDOMs are enabled, go to *Global > System > Certificates*. **b.** Click *Import > CA Certificate*. **c.** Set the *Type* to *File* and upload the CA certificate file from the management computer.

<!-- page 117 -->

**d.** Click *OK*. The imported CA certificate is named *CA_Cert_N* or *G_CA_Cert_N* when VDOMs are enabled, where *N* starts from *1* and increments for each imported certificate, and *G* stands for global range. **e.** Click *Import > Local Certificate*. **f.** Set the *Type* to *Certificate*, upload the certificate file and key file, enter the password, and enter the certificate name.

**g.** Click *OK*. The imported certificates are listed on the *Certificates* page. **3.** Change the WiFi certificate settings: **a.** Go to *WiFi & Switch Controller > WiFi Settings*. **b.** In *WiFi certificate*, select the imported local certificate. **c.** In the *WiFi CA certificate*, select the imported CA certificate. **d.** Click *Apply*.

**To replace a WiFi certificate using the CLI:**

```
config system global
    set wifi-ca-certificate <name of the imported CA certificate>
    set wifi-certificate <name of the imported certificate signed by the CA>
end
```

**To restore the factory default WiFi certificates using the CLI:**

```
config system global
    set wifi-ca-certificate "Fortinet_CA"
    set wifi-certificate "Fortinet_Factory"
end
```

As the factory default certificates are self-signed, WiFi clients need to accept it at the connection prompt or import the *Fortinet_CA* certificate to validate it.

### Additional Information

The *Fortinet_Wifi* certificate can be updated automatically through the FortiGuard service certificate bundle update.

If the built-in *Fortinet_Wifi* certificate has expired and not been renewed or replaced, WiFi clients can still connect to the WPA2-Enterprise SSID with local user-group authentication by ignoring any warning messages or bypassing *Validate server certificate* (or similar) options.

<!-- page 118 -->

## Configuring WiFi with WSSO using Windows NPS and user groups

You can configure Wireless Single Sign-On (WSSO) using a Network Policy Server (NPS) and FortiGate user groups.

In the following example, the WiFi users are students at a school. The user group belongs to a Windows Active Directory (AD) group called *WiFiAccess*. When the users enter their WiFi user names and passwords, the FortiGate checks the local group *WiFi*. Since this user group has been set up on a remote authentication dial-in user service (RADIUS) server, the FortiGate performs user authentication against the NPS or RADIUS server. If the user is successfully authenticated, the FortiGate checks for a policy that allows the *WiFi* group access.

**To configure WSSO using Windows NPS and user groups:**

**1.** Register the FortiGate as a RADIUS client on the NPS: **a.** In the NPS, go to *RADIUS Clients and Servers > RADIUS Clients*. **b.** Right-click *RADIUS Clients* and select *New*. **c.** Enter the FortiGate information:

- Name

- IP address (`172.20.120.142`)

- Shared secret (password) **d.** Click *OK*. The FortiGate properties view:

<!-- page 119 -->

**2.** Create a connection request policy: **a.** Go to *Policies > Connection Request Policies*. **b.** Right-click *Connection Request Policies* and select *New*. **c.** Enter the policy name (`WiFi`) and select the type of network access server. **d.** Click *Next*. The *Specify Conditions* window opens. **e.** Click *Add* and under *Connection Properties*, select *Client IPv4 Address*. **f.** Configure the *Client IPv4 Address* as the FortiGate IP address. **g.** Keep clicking *Next* and leave the default settings until you can click *Finish*.

**3.** Create a network policy: **a.** Go to *Policies > Network Policies*. **b.** Right-click *Network Policies* and select *New*. **c.** Enter the policy name (`WiFi-Access`) and select the type of network access server. **d.** Click *Next*. The *Specify Conditions* window opens. **e.** Click *Add* and under *Groups*, select *Windows Groups*.

<!-- page 120 -->

**f.** Click *Add Groups* and enter the Windows AD group, *WiFiAccess*, as the *object name to select*. **g.** Click *OK*, then *Next* twice to advance to the *Configure Authentication Methods* window. **h.** For *EAP Types*, click *Add* and select *Microsoft: Protected EAP (PEAP)*. **i.** Click *OK*. **j.** For *Less secure authentication methods*, make sure only the *Microsoft Encrypted Authentication* *version 2 (MS-CHAP-v2)* and *User can change password after it has expired* checkboxes are selected. **k.** Keep clicking *Next* and leave the default settings until you can click *Finish*. The WiFi-Access network policy conditions properties view:

The WiFi-Access network policy constraints properties view:

**4.** Configure the FortiGate to use the RADIUS server: **a.** In FortiOS, go to *User & Authentication > RADIUS Servers*. **b.** Click *Create New*.

<!-- page 121 -->

**c.** Enter the server information:

- Name (`DC-RADIUS`)

- Authentication method (click *Specify* and select *MS-CHAP-v2*)

- Domain controller IP address

- Server secret

**d.** Optionally, you can click *Test Connectivity*. After you enter the user ID and password, the result should be successful. **e.** Click *OK*. **5.** Configure the WiFi user group: **a.** Go to *User & Authentication > User Groups*. **b.** Click *Create New*. **c.** Enter the user group information:

- Name

- Type (select *Firewall*) **d.** Under *Remote Groups*, click *Add*. The *Add Group Match* pane opens. **e.** In the *Remote Server* dropdown, select the RADIUS server you just configured (*DC-RADIUS*). **f.** For *Groups*, click *Any*. **g.** Click *OK* to add the server. **h.** Click *OK* to save the user group.

**6.** Create an SSID with RADIUS authentication: **a.** Go to *WiFi & Switch Controller > SSIDs*. **b.** Click *Create New > SSID*.

<!-- page 122 -->

**c.** Configure the interface and enable *DHCP Server*. **d.** Enter the Address range.

**e.** Configure the *WiFi Settings* section:

- For *Security Mode*, select *WPA2 Enterprise*.

- For *Authentication*, click *Local* and add the *WiFi* user group.

Local vs RADIUS Server Authentication:

- Local: PEAP terminates on the FortiGate, and FortiGate uses the built-in Fortinet_WiFi certificate for the connection by default. To select a different certificate, see Replacing WiFi certificate on page 116 for details.

- RADIUS Server: PEAP is forwarded to the RADIUS Server.

**f.** Click *OK*. **7.** Create a security policy: **a.** Go to *Policy & Objects > Firewall Policy*. **b.** Click *Create New*. **c.** Configure the policy to have the SSID you created in step 6 as the *Incoming Interface* and the WiFi user group you created in step 5 as the *Source*. **d.** Configure other settings as needed.

<!-- page 123 -->

**e.** Click *OK*.

**To verify the WSSO authentication:**

**1.** From the wireless client, the wireless settings may ask for the CA certificate for the PEAP connection.

- On Android devices, you can select *Use system certificate* since the default FortiGate_WiFi certificate is signed by a public CA. If asked to specify the domain, enter `fortinet.com`. See the example Android WiFi client settings:

- Alternatively, select *Don't Validate* to bypass validating the certificate used in the PEAP connection. **2.** Use the credentials of a user that belongs to the Windows AD WiFiAccess group to verify that you have been successful authenticated.

<!-- page 124 -->

**a.** Try connecting to the WiFi network. **b.** Get authenticated. **c.** Browse the internet. **3.** Go to *Dashboard > WiFi > Clients By FortiAP* to see a list of logged on WiFi users.

**4.** Go to *Dashboard > User & Devices > Firewall Users*. The logged on user will be authenticated by Firewall Authentication and listed here.

## Enabling Beacon Protection

You can enable Beacon Protection on WPA3 SSIDs which improves Wi-Fi security by protecting beacon frames. Beacon Protection was introduced in WPA3 and is designed to enhance security in Wi-Fi networks by protecting the integrity of the beacon frames, which are essential for network discovery and connection establishment. This helps devices discover and connect to legitimate networks, reducing attack risks.

Beacon Protection is supported on FortiAP Wi-Fi 6E and Wi-Fi 7 models running FAP 7.6.1 and later.

**CLI Changes:**

```
config wireless-controller vap
  edit <name>
    set beacon-protection {enable | disable}
end
```

Beacon Protection is disabled by default.

**To enable Beacon Protection from the FortiGate:**

```
config wireless-controller vap
    edit "wpa3-sae-beacon"
        set ssid "wpa3-sae-beacon"
        set security wpa3-only-enterprise
        set pmf enable
        set beacon-protection enable
        set auth radius
        set radius-server "peap"
        set local-bridging enable
        set schedule "always"
    next
end
```

<!-- page 125 -->
**To assign Beacon Protection to a FortiAP profile:**

```
conf wireless-controller wtp-profile
  edit FAP441K-default
    conf radio-2
      set vaps wpa3-sae-beacon
    end
  next
end
```

**To verify that Beacon Protection is assigned and enabled on a FortiAP:**

```
FortiAP-441K # vcfg
-------------------------------VAP Configuration
                                                   1----------------------------
Radio Id  1 WLAN Id  0 wpa3-sae-beacon ADMIN_UP(INTF_UP) init_done 0.0.0.0/0.0.0.0 unknown (-1)
           vlanid=0, intf=wlan10, vap=0x28a9202c, bssid=38:c0:ea:f1:51:70
           11ax high-efficiency=enabled target-wake-time=enabled
           bss-color-partial=enabled
           mesh backhaul=disabled
           local_auth=disabled standalone=disabled nat_mode=disabled
           local_bridging=enabled split_tunnel=disabled layer3_roaming=disabled
           intra_ssid_priv=disabled
           mcast_enhance=disabled igmp_snooping=disabled
           mac_auth=disabled fail_through_mode=disabled sta_info=0/0
           mac=local, tunnel=8023, cap=8ce0, qos=disabled
           prob_resp_suppress=disabled
           rx sop=disabled
           sticky client remove=disabled
           mu mimo=enabled
                                     ldpc_config=rxtx
           dhcp_option43_insertion=enabled
                                                    dhcp_option82_insertion=disabled
           dhcp_enforcement=disabled
           access_control_list=disabled
           bc_suppression=dhcp dhcp-ucast arp
           auth=WPA3 Enterprise Only, RADIUS, AES WPA keyIdx=6, keyLen=16, keyStatus=1,
gTsc=000000000000
           key=92c6ab16 9239a724 bd20eaad e677d35c
           pmf=required
           beacon_prot=enabled
```

The following Beacon frame capture shows the FortiAP adds a message integrity check (MIC) element to the Beacon frames of SSID with Beacon Protection enabled:

<!-- page 126 -->

```
IEEE 802.11 Wireless Management
    Fixed parameters (12 bytes)
    Tagged parameters (509 bytes)
        Tag: SSID parameter set: wpa3-sae-beacon
        Tag: Supported Rates 6(B), 9, 12(B), 18, 24(B), 36, 48, 54, [Mbit/sec]
        Tag: Traffic Indication Map (TIM): DTIM 0 of 0 bitmap
        Tag: Country Information: Country Code US, Environment Indoor
        Tag: Power Constraint: 0
        Tag: TPC Report Transmit Power: 24, Link Margin: 0
        Tag: Extended Supported Rates Unknown Rate, [Mbit/sec]
        Tag: RSN Information
        Tag: QBSS Load Element 802.11e CCA Version
        Tag: RM Enabled Capabilities (5 octets)
        Tag: HT Capabilities (802.11n D1.10)
        Tag: HT Information (802.11n D1.10)
        Tag: Extended Capabilities (13 octets)
        Tag: VHT Capabilities
        Tag: VHT Operation
        Tag: VHT Tx Power Envelope
        Tag: Reserved (201): Undecoded
        Tag: Reserved (244): Undecoded
        Ext Tag: HE Capabilities (IEEE Std 802.11ax/D3.0)
        Ext Tag: HE Operation (IEEE Std 802.11ax/D3.0)
        Ext Tag: Spatial Reuse Parameter Set
        Ext Tag: MU EDCA Parameter Set
        Tag: Vendor Specific: Qualcomm Inc.
        Tag: Vendor Specific: Fortinet Inc.
        Tag: Vendor Specific: Fortinet Inc.
        Tag: Vendor Specific: Fortinet Inc.
        Tag: Vendor Specific: Microsoft Corp.: WMM/WME: Parameter Element
        Tag: Vendor Specific: Qualcomm Inc.
        Tag: Vendor Specific: Qualcomm Inc.
        Tag: Management MIC
            Tag Number: Management MIC (76)
            Tag length: 16
            KeyID: 6
            IPN: a00300000000
            MIC: 0cc6d9f2580036f1
```

The 11th octet in "Extended Capabilities" has the Beacon Protection Flag enabled.

```
Tag: Extended Capabilities (13 octets)
            Tag Number: Extended Capabilities (127)
            Tag length: 13
            Extended Capabilities: 0x04 (octet 1)
            Extended Capabilities: 0x00 (octet 2)
            Extended Capabilities: 0x0f (octet 3)
            Extended Capabilities: 0x02 (octet 4)
            Extended Capabilities: 0x00 (octet 5)
            Extended Capabilities: 0x00 (octet 6)
            Extended Capabilities: 0x00 (octet 7)
            Extended Capabilities: 0x0040 (octets 8 & 9)
            Extended Capabilities: 0x40 (octet 10)
            Extended Capabilities: 0x10 (octet 11)
                .... ...0 = Complete List of NonTxBSSID Profiles: False
                .... ..0. = SAE Password Identifiers In Use: False
                .... .0.. = SAE Passwords Used Exclusively: False
                .... 0... = Enhanced Multi-BSSID Advertisement Support: False
                ...1 .... = Beacon Protection Enabled: True
                ..0. .... = Mirrored SCS: False
                .0.. .... = OCT: False
                0... .... = Local MAC Address Policy: False
            Extended Capabilities: 0x00 (octet 12)
            Extended Capabilities: 0x00 (octet 13)
```

<!-- page 127 -->
## Configuring the RADIUS Called Station ID setting

You can configure an AP to send a Called Station ID to a RADIUS server in the Access-Request packet when a client connects to a station. You can select if you want to send either the FortiAP MAC address, IP address, or AP Name. In a large distributed network, it can be useful to know which location a client is connected to.

**To configure the called station ID:**

**1.** Set the called station ID type. In this example, the called station ID type is set to AP name.

```
config wireless-controller vap
  edit "wifi3"
    set ssid "FOS_81F_3G_ent"
    set called-station-id-type apname
    set security wpa2-only-enterprise
    set fast-bss-transition enable
    set auth radius
    set radius-server "peap"
    set schedule "always"
  next
end
```

| `called-station-id-type` | Select the called station ID type you want to send to the RADIUS server: • `mac`: Sends the FortiAP's board MAC address and SSID name using the MAC:SSID format. • `ip`: Sends the FortiAP's local IP address and SSID name using the IP:SSID format. • `apname`: Sends the FortiAP and SSID name using the APName:SSID format. |
|---|---|

**2.** Set an AP name.

```
  config wireless-controller wtp
   edit "FW81FD-WIFI0"
     set name "FWF-81F-2R-LR"
  next
end
```

<!-- page 128 -->
To verify, check the RADIUS request packet. The called station ID is sent in the following format: `FWF-81F-2R-LR:FOS_81F_3G_ent`.
