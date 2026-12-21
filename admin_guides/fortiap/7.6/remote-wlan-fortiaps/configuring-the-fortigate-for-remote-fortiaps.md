---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Remote WLAN FortiAPs"
title: "Configuring the FortiGate for remote FortiAPs"
pages: [320, 325]
---

# Configuring the FortiGate for remote FortiAPs

<!-- page 320 -->

This section assumes that you have already defined SSIDs and now want to make them available to remote FortiAPs.

**1.** Create FortiAP profiles for the Remote LAN FortiAP models. If you were not already using Remote LAN FortiAP models, you will need to create FortiAP profiles for them. In the FortiAP profile, you specify the SSIDs that the FortiAP will broadcast. For more information, see Creating a FortiAP profile on page 41. **2.** If you want to configure split tunneling, you must do the following: **a.** enable split tunneling in the FortiGate GUI **b.** apply split tunneling to a FortiAP profile **c.** configure split tunneling behavior in the FortiAP CLI **d.** enable split tunneling in the SSID **3.** Configure a FortiAP to connect to FortiGate **4.** Preauthorize a FortiAP for automatic authorization.

## Enable split tunneling options

By default, split tunneling options are not visible in the FortiGate GUI. You can make these options visible using the following CLI command:

```
config system settings
   set gui-fortiap-split-tunneling enable
end
```

Once you enable split tunneling, you can apply it via the FortiAP profile.

<!-- page 321 -->

## Apply split tunneling

**To apply split tunneling - FortiGate GUI:**

Go to *WiFi and Switch Controller > SSIDs* and edit your SSID. In the *WiFi Settings* section, enable *Split Tunneling*.

Go to *WiFi Controller > FortiAP Profiles* and edit the FortiAP Profile(s) that apply to the AP types used in the WiFi network. In the *Split Tunneling* section, enable *Include Local Subnet* and *Split Tunneling Subnet(s)*. You can enter a list of the destination IP address ranges.

- Depending on how you configure split tunneling behavior in the CLI (see Configure split tunneling behavior on page 321), you can decide if you want the listed IP addresses to be tunneled to the FortiGate, or if you want to avoid tunneling these IP addresses to the FortiGate.

## Configure split tunneling behavior

There are two methods the FortiAP can use to tunnel networks from the remote AP:

- **Tunnel:** Define the subnets in the profile that you *want* to tunnel to the FortiGate. These are usually the IP subnets that contain internal corporate applications such as file shares. If you want the remote wireless client to be able to communicate with internal devices at their home/remote site, clear the *Include Local Subet* checkbox in the FortiAP profile.

- **Local:** Define the subnets that you *do not* want to be tunneled back to the FortiGate. Use this method if you want all traffic to be inspected by the FortiGate, including traffic destined for the internet. This method is more secure but can add latency to the user's internet browsing. If you want the remote wireless client to be able to communicate with internal devices at their home/remote site, select the *Include Local Subnet* checkbox in the FortiAP profile.

From the FortiGate CLI, enter the following commands to change the split tunneling behavior in a FortiAP profile:

```
config wireless-controller wtp-profile
   edit <profile_name>
       set split-tunneling-acl-path {tunnel | local}
   end
 end
```

**To configure split tunneling addresses:**

In this example, split tunneling is configured on the example-ssid WiFi network. On FortiAP model 21D, traffic destined for the 192.168.x.x range will not be routed through the FortiGate WiFi controller. This private IP address range is typically used as a LAN by home routers.

```
config wireless-controller vap
   edit example-ssid
      set split-tunneling enable
   end
config wireless-controller wtp-profile
   edit FAP21D-default
      set split-tunneling-acl-local-ap-subnet enable
      config split-tunneling-acl
         edit 1
            set dest-ip 192.168.0.0 255.255.0.0
         end
      end
```

<!-- page 322 -->
To enter multiple subnets, create a split-tunneling-acl entry for each one.

**To override the split tunneling settings on a FortiAP:**

If the FortiAP Profile split tunneling settings are not appropriate for a particular FortiAP, you can override the settings on that unit.

```
config wireless-controller wtp
   edit FAP321C3X14019926
      set override-split-tunnel enable
      set split-tunneling-acl-local-ap-subnet enable
      config split-tunneling-acl
         edit 1
            set dest-ip 192.168.10.0 255.255.255.0
         end
      end
```

## Enable split tunneling on SSIDs

Once you create your FortiAP profile, you need to enable split tunneling on the SSIDs you want to use on the remote APs.

**1.** Go to *WiFi and Switch Controller > SSIDs* and edit the SSIDs the remote AP will use. **2.** Enable *Split tunneling*. **3.** Click *OK*.

## Configure a FortiAP unit to connect to FortiGate

Prior to providing a remote WLAN FortiAP unit to an employee, you need to preconfigure the FortiAP to connect to your FortiGate WiFi controller.

**To pre-configure a FortiAP - GUI:**

**1.** Plug the FortiAP you want to deploy into a port or VLAN that has DHCP configured.

- If no DHCP server is available, the default IP information to log in to the AP is: *IP Address:* 192.168.1.2 *Subnet Mask:* 255.255.255.0 *DGW:* 192.168.1.1 **2.** Look for the assigned IP Address on the router or DHCP server. If no DHCP server is available, use a cross-over cable to connect your Ethernet port directly to the LAN port on the AP. **Note:** You might need a power adapter for the FortiAP if POE is not available. **3.** From a web browser, access your FortiAP at `https://<FAP-IP>` where `<FAP-IP>` is the IP address of the FortiAP.

<!-- page 323 -->

**4.** Log in with username `admin` and no password. **5.** From the FortiAP page, click *Local Configuration*. **6.** In the *AC Discovery Type* field, select how you want the FortiAP to discover the controller and complete any required fields: For more information on discovery methods, refer to Advanced WiFi controller discovery on page 243.

- *Auto:* Automatically cycle through all six of the discovery methods until it establishes an AC connection.

- *Static:* Provide up to three Static IP Addresses (most likely the public facing IP addresses for remote workers).

- *DHCP:* Use DHCP Option 138.

- *DNS:* Provide up to three FQDN entries that are resolvable by the FortiAP.

- *FortiAP Cloud:* Enter your FortiCloud username and password. **7.** In the *AP Data Channel Security* field, select *IPsec Enabled*. **8.** Click *OK* to save your changes.

**To pre-configure a FortiAP - CLI:**

**1.** Connect the FortiAP to the FortiGate unit. **2.** Go to *WiFi and Switch Controller > Managed FortiAPs* and wait for the FortiAP to be listed. Click *Refresh* periodically to see the latest information. Note the *Connected Via* IP address. **3.** Right click the row of the FortiAP that you want to connect to and then select *>_ Connect to CLI*. The CLI Console window opens. **4.** If the password prompt appears, then enter the required password. By default, no password is set. **5.** Enter the following commands to set the FortiGate WiFi controller IP address. This IP address is the FortiGate Internet-facing IP address, in this example 172.20.120.142. `cfg -a AC_IPADDR_1=172.20.120.142`

`cfg -c` **6.** To log out of the FortiAP CLI, enter `exit`.

### Applying configurations to multiple FortiAPs

If you have multiple FortiAPs that you need to configure, you can save a backup configuration file and use the restore function to apply these configurations to other FortiAPs. In order for this method to work, the firmware version of all your FortiAPs must match.

**To apply configurations to multiple FortiAPs:**

**1.** From your FortiAP page, in the top right corner, click to expand the *admin* menu.

<!-- page 324 -->

**2.** Click *Backup Configuration* to save a configuration file. **3.** Log in to the FortiAP page that you want to apply to configuration to. **4.** Click to expand the *admin* menu. **5.** Click *Restore Configuration* and select the configuration file you created.

## Preauthorize a FortiAP unit for automatic authorization

By preauthorizing FortiAP units, you facilitate their automatic authorization on the network. Also, you can assign each unit a unique name, such as the employee name, for easier tracking.

**1.** Go to *WiFi and Switch Controller > Managed FortiAPs* and create a new entry. **2.** Enter the *Serial Number* of the FortiAP unit and give it a *Name*. **3.** Select the appropriate *FortiAP Profile*. **4.** Click *OK*. **5.** Repeat steps 1 to 4 for each FortiAP.

<!-- page 325 -->
