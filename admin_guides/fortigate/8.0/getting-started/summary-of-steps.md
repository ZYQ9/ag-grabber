---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "Summary of steps"
pages: [33, 56]
---

# Summary of steps

<!-- page 33 -->

Recent FortiGate models include a new BIOS version with a security enhancement that requires you to register your FortiGate and download the registration information to your FortiGate before you have complete access to the GUI or CLI. You must also register your FortiGate before you can upgrade its firmware.

These steps summarize how to get your FortiGate up and running by using the GUI. For information about the Command Line Interface (CLI), see Using the CLI on page 80.

**1.** Set up your FortiGate for initial management access through the GUI. See Setting up FortiGate for management access on page 34.

| **For more information** | **Go to** |
|---|---|
| Physical appliances, such as FortiGate | Go to FortiGate/FortiOS Hardware Guides to view QuickStart Guides for all supported FortiGate models. |
| Hypervisors, such as FortiGate-VM on ESXi, KVM, Hyper-V, and so on. | Go to FortiGate Public Cloud or FortiGate Private Cloud and follow the deployment section of the administration guide for your hypervisor, for example, Microsoft Hyper-V Administration Guide > Deployment. |

Depending on the topology and FortiGate model, internet access may not yet be configured for the FortiGate. **2.** Log in to the GUI and change your password to meet the password policy requirements. See Logging in to FortiOS GUI on page 35. FortiOS detects whether FortiGate has internet access to prepare for device registration to FortiCare. If no internet access is detected on recent FortiGate models, a wizard is displayed to help. See Configuring internet access for recent FortiGate models on page 37. **3.** Register the FortiGate to FortiCare:

- For recent FortiGate models, see Registering recent FortiGate models on page 41.

- For older FortiGate models, see Registering FortiGate models on page 44. If no internet access, FortiGate cannot be registered until later in the setup. **4.** Complete the *FortiGate Setup* wizard. See Completing the FortiGate Setup wizard on page 47. **5.** Complete the basic configuration steps for FortiOS if needed. After this step, all FortiGate models should have internet access. See Configuring basic settings on page 49. **6.** Configure a policy for the FortiGate to give clients behind FortiGate access to the internet. See Configuring a firewall policy on page 53. **7.** Back up the configuration. See Backing up the configuration on page 54. **8.** If necessary, troubleshoot the installation. See Troubleshooting your installation on page 55.

After completing the Getting started section, next steps can include:

- Getting familiar with the FortiOS GUI and CLI:

- See Using the GUI on page 56.

- See Using the CLI on page 80.

- Using the FortiAI assistant and CLI Code Lab to understand and configure FortiOS features. See FortiAI assistant and CLI Code Lab on page 95.

<!-- page 34 -->

- Configuring FortiOS features. The following table lists a few of the features available with FortiOS. Many additional features are available:

| **For** | **Go to** |
|---|---|
| Security profiles | See antivirus, IPS, web filter, and application control. |
| VPN | See IPsec VPN on page 3144. |
| Fortinet Security Fabric | See Fortinet Security Fabric on page 4843. |
| User & Authentication | See User & Authentication on page 3924. |
| Software-defined wide area network (SD-WAN) | See SD-WAN on page 1162. |
| Zero Trust Network Access (ZTNA) | See Zero Trust Network Access on page 1848. |

## Setting up FortiGate for management access

After you receive your FortiGate, open the box, connect the cables for management and internet access, and use a management computer to access the FortiOS GUI.

For information about setting up FortiGate on hypervisors, such as FortiGate-VM on ESXi, KVM, Hyper-V, and so on, go to FortiGate Public Cloud or FortiGate Private Cloud and follow the deployment section of the administration guide for your hypervisor and cloud computing platform, for example, Microsoft Hyper-V Administration Guide > Deployment.

**To set up FortiGate for initial management access:**

**1.** Unpack the FortiGate box, and locate the following items:

- FortiGate device

- Power cable

- Ethernet cable You will also need to provide the following items:

- Second Ethernet cable. Only one Ethernet cable is provided to connect the FortiGate to a management computer. Locate a second Ethernet cable to connect the FortiGate to a port for internet access.

- Management computer to access the FortiOS GUI **2.** Use the power cable to connect the FortiGate to a power source. **3.** Use one Ethernet cable to connect the management port on the FortiGate to a management computer. The default interface used for management differs from model to model. On most units with a single dedicated management port, the port is named MGMT. On units with multiple management ports, the names MGMT1 and MGMT2 are used. On units without dedicated management ports, port1 is used for initial management access, and the port can be part of a virtual switch group. The following example is for a FortiGate 80F, which uses port1 for initial management access. For information about your FortiGate hardware model, go to FortiGate/FortiOS Hardware Guides.

<!-- page 35 -->

**4.** Use a second Ethernet cable to connect the WAN on the FortiGate to an upstream router, switch, or modem with access to the internet. On some FortiGate models, dedicated WAN interface(s) labeled WAN1, WAN2, and so on are available. If no dedicated WAN interfaces are present, select an interface of your choice for the WAN connection. Internet access is available when the FortiGate model has addressing mode set to DHCP by default on the WAN interface, and the WAN interface is connected to a network with a DHCP server assigning the correct IP and gateway for internet access. If these conditions are not met, then internet access is not available after connecting your WAN interface.

- For recent FortiGate models, a setup wizard is displayed after you log in to FortiOS to help configure internet access. See Configuring internet access for recent FortiGate models on page 37.

- For older FortiGate models, see Configuring basic settings on page 49 to configure internet access. **5.** On the management computer, assign an address in the 192.168.1.0/24 network. **6.** Log in to the FortiOS GUI. See Logging in to FortiOS GUI on page 35 for next steps.

## Logging in to FortiOS GUI

You can log in to the FortiOS GUI after completing FortiGate management access setup. See Setting up FortiGate for management access on page 34 for details.

**To log in to FortiOS GUI:**

**1.** In a web browser, go to https://192.168.1.99. By default, the management interface or the internal interface is configured to allow HTTPS access with the IP address 192.168.1.99. The login page is displayed in your browser.

**2.** Log in:

- In the *Username* field, enter `admin`.

- leave the *Password* field blank.

- Click *Login*. The *Change Password* dialog box is displayed.

<!-- page 36 -->

Starting in FortiOS 7.6.5, the password policy is enabled and enforced. You must change the `admin` password to meet the policy requirements. See also Password policy on page 4183.

**3.** Change the password and click *OK*. The login page is displayed again. **4.** Log in again:

- In the *Username* field, enter `admin`.

- In the *Password* field, enter your new password.

- Click *Login*.

After you log in, FortiOS checks for an internet connection, and next steps depend on your FortiGate model:

- For recent FortiGate models, the *Detecting internet access for device registration* dialog box is displayed.

When FortiOS detects internet access, the wizard moves automatically to the next step, and you proceed to device registration. See Registering recent FortiGate models on page 41.

When FortiOS does not detect internet access, it remains on the *Detecting internet access for device* *registration* dialog box, and you can use it to:

<!-- page 37 -->

- Configure a WAN interface for internet access. See Configuring internet access for recent FortiGate models on page 37.

- Upload an off-network license file to FortiGate in an air-gapped environment. See Registering recent FortiGate models in an air-gapped environment on page 43.

- Postpone device registration to access the seven-day setup period to configure the FortiGate before device registration. See Postponing registration to access the setup period on page 38.

- For older FortiGate models, the *FortiGate Setup* wizard is displayed:

- When internet access is detected, the *FortiGate Setup* wizard starts on the *Register with FortiCare* step. See Registering FortiGate models on page 44 for next steps.

- When no internet access is detected, the *FortiGate Setup* wizard starts on the *Migrate Config with* *FortiConverter* step. See Completing the FortiGate Setup wizard on page 47 for next steps.

### Configuring internet access for recent FortiGate models

This section applies to FortiGate models with the latest BIOS version. For older FortiGate models, skip this step and go to Registering FortiGate on page 41.

The *Detecting internet access for device registration* dialog box helps you configure internet access for the FortiGate to prepare for device registration to FortiCare.

**To configure internet access:**

**1.** After logging in to FortiOS for the first time and the while the *Detecting internet access for device* *registration* dialog box is displayed, use an Ethernet cable to connect the WAN port on the FortiGate to an upstream router, switch, or modem with access to the internet. If you have already connected an Ethernet cable, unplug the cable, and plug it in again. Internet access is available when the FortiGate model has addressing mode set to DHCP by default on the WAN interface, and the WAN interface is connected to a network with a DHCP server assigning the correct IP and gateway for internet access. **2.** If FortiGate does not connect to the internet, configure the WAN interface using the GUI or CLI:

<!-- page 38 -->

- For the GUI: **i.** Select *Configure WAN interface*. The *Configure WAN interface* dialog box is displayed.

**ii.** Configure the options, and click *OK*.

- For the CLI, select *CLI setup* to configure the interface IP address and gateway:

```
config system interface
    edit <interface>
        set mode static
        set ip <address> <netmask>
    next
end
config router static
    edit 0
        set gateway <gateway IP>
        set device <interface>
    next
end
```

When FortiGate connects to the internet, the GUI displays the following page:

Your next step is to register the FortiGate to FortiCare. Go to Registering recent FortiGate models on page 41. On the Register with FortiCare dialog box, you have the option of postponing registration to access the seven-day setup period. See Postponing registration to access the setup period on page 38.

### Postponing registration to access the setup period

This section applies to FortiGate models with the latest BIOS version running FortiOS 8.0.0 or later.

<!-- page 39 -->

Newer FortiGate models are allowed seven days to configure the FortiGate before device registration to FortiCare is enforced. During the seven-day setup period, administrators can also manually upgrade or downgrade the device using the GUI and CLI. When the seven-day setup period expires, you must register the FortiGate to FortiCare to continue accessing the GUI and CLI.

The seven-day setup period starts when the FortiGate is first powered up and counts down while the device is powered up. Log out of FortiOS and power down FortiGate to pause the countdown. The setup period reflects the cumulative device uptime and ends after seven days or when the FortiGate is registered to FortiCare, whichever occurs first.

The setup period allows, for example, distributors to configure FortiGates before sending the devices to end users for low-touch or zero-touch provisioning. End users can receive FortiGates after the seven-day setup period has expired. In this case, registration to FortiCare will be required at first login.

Click the *Postpone registration* button on the following dialog boxes to access the seven-day setup period:

- The *Detecting internet access* for device registration dialog box when FortiOS detects no internet access for FortiGate

- The *Register with FortiCare* dialog box when FortiOS detects internet access for FortiGate and automatically proceeds to this screen

**To postpone registration and access the setup period:**

**1.** After logging in to FortiOS for the first time and the *Detecting internet access for device registration* dialog box is displayed, click *Postpone registration*. The *Postpone registration* dialog box is displayed. It shows 6 days and 23 hours of FortiGate uptime remain until registration is required.

**2.** Click *Understood, I will register later*. The *FortiGate Setup* wizard is displayed. **3.** Click *Later* to proceed to the GUI and configure the device. **4.** When done configuring the FortiGate, send the device to the end user to configure internet access and register the FortiGate with FortiCare. End users must use their account to register the FortiGate to FortiCare. **5.** When the device is not registered or configured for internet after seven days of uptime, the seven-day setup period expires, and the *Postpone registration* button is grayed out.

<!-- page 40 -->

**To postpone registration from the Register with FortiCare dialog box:**

**1.** After logging in to FortiOS for the first time and FortiOS detects an internet connection, a confirmation dialog box is displayed. :

Then the *Register with FortiCare* dialog box is displayed.

**2.** Postpone registration: **a.** Click *Postpone registration*. The *Postpone registration* dialog box is displayed with the remaining setup time. **b.** Click *Understood, I will register later*. The *FortiGate Setup* wizard is displayed. **c.** Click *Later* to proceed to the GUI and configure the device. **3.** After the seven-day setup period ends, the *Postpone registration* button is no longer available, and you must register with FortiCare or log out.

<!-- page 41 -->

You can reset the seven-day setup period by performing a factory reset on the FortiGate or restoring the firmware. The seven-day setup period starts again when the FortiGate is powered up.

## Registering FortiGate

The FortiGate, and then its service contract, must be registered to have full access to Fortinet Customer Service and Support, and FortiGuard services. The FortiGate can be registered in either the FortiGate GUI or the FortiCloud support portal. The service contract can be registered from the FortiCloud support portal.

The service contract number is needed to complete registrations on the FortiCloud support portal. You can find this 12-digit number in the email that contains your service registration document (sent from do-not-reply-contract@fortinet.com) in the service entitlement summary.

Recent FortiGate models include a new BIOS version with a security enhancement that requires you to register your FortiGate and download the registration information to your FortiGate before you have complete access to the GUI or CLI. You must also register your FortiGate before you can upgrade its firmware.

Although it is recommended to register all FortiGate models to FortiCare, it is not required for older FortiGate models without the latest BIOS version.

This topic contains the following sections:

- Registering recent FortiGate models on page 41 You can temporarily postpone registration to access the seven-day setup period. See Postponing registration to access the setup period on page 38.

- Registering recent FortiGate models in an air-gapped environment on page 43

- Registering FortiGate models on page 44

- Registering on the FortiCloud support portal on page 45

- Bypassing FortiCare registration on page 46

### Registering recent FortiGate models

For recent FortiGate models with the new BIOS version, FortiCare registration is required after new GUI login. When logging in to the FortiOS GUI for the first time on a new FortiGate installation, you are directed to the FortiCare registration dialog box to register your device with FortiCare. You must register the FortiGate to FortiCare before you can access the GUI for further device configuration.

For the list of affected devices, see Registration before device configuration FAQ.

Until the device is registered with FortiCare, the FortiOS CLI is read-only, except for the following commands:

- `config firewall`

- `policy`: Configure IPv4/IPv6 policies.

- `config ftp-proxy`

- `config router`

- `setting`: Configure router settings.

- `static`: Configure IPv4 static routing tables.

<!-- page 42 -->

- `static6`: Configure IPv6 static routing tables.

- `config system`

- `admin`: Configure admin users.

- `central-management`: Configure central management.

- `dns`: Configure DNS.

- `interface`: Configure interfaces.

- `pppoe-interface`: Configure the PPPoE interfaces.

- `settings`: Configure VDOM settings.

- `config web-proxy`

Only a subset of settings related to network configurations are supported.

**To register recent FortiGate models with FortiCare:**

**1.** Log in to the FortiOS GUI. The *Register with FortiCare* dialog box is displayed:

**2.** With *FortiCloud* set to *Login*, complete the fields, and click *OK* to register with FortiCare. If you do not want to register the device now, click *Log Out*, and register the device another time. However, you will be unable to access the GUI for further device configuration. The *FortiGate Setup* wizard is displayed.

<!-- page 43 -->

**3.** Click *Begin* to continue. See Completing the FortiGate Setup wizard on page 47.

### Registering recent FortiGate models in an air-gapped environment

This section applies to FortiGate models with the latest BIOS version.

The FortiGate setup wizard can be used to manually upload a previously downloaded license file, allowing successful registration even when the device is unable to reach FortiCare. On FortiCare, register the FortiGate, download the license file, and use the wizard to upload the offline license file to the off-network FortiGate. As long as the FortiGate serial number in the license file matches the serial number of the off-network FortiGate, the device is considered registered. This is particularly useful for air-gapped environments where the lack of internet connectivity is by design.

**To register an off-network FortiGate to FortiCare:**

**1.** Go to FortiCare, log in, and register the FortiGate using the Asset Management portal. See Registering assets. **2.** From FortiCare, download the license file. See Viewing licenses and keys.

**3.** On the off-network FortiGate, log in to FortiOS and select *Upload off-network license file*.

<!-- page 44 -->

**4.** Upload the off-network license file and click *OK*.

Once the upload is completed and the serial number in the license file matches the serial number of the FortiGate, the following screen is displayed:

**5.** Click *OK* to continue to proceed to the *FortiGate Setup* wizard. See Completing the FortiGate Setup wizard on page 47.

### Registering FortiGate models

This section applies to older FortiGate models without the latest BIOS version.

For FortiGate models connected to the internet, you have the option of registering the device with FortiCare using the Setup wizard.

<!-- page 45 -->

**To register FortiGate models in the GUI:**

**1.** Connect to the FortiGate GUI. The FortiGate Setup wizard appears.

**2.** Click *Begin*. The *Register with FortiCare* step is displayed.

**3.** Register the FortiGate to FortiCare, and click *OK*. The next step in the wizard is displayed. Complete the wizard, or click *Later* to complete the wizard later. See Completing the FortiGate Setup wizard on page 47 for details. **4.** Go to *System > FortiGuard* and click *Activate subscription*.

In the CLI use `exec fortiguard-log certificate-activation <code>`. **5.** Enter the contract registration code from your service registration document. **6.** Click *OK*.

### Registering on the FortiCloud support portal

**To register the FortiGate on the FortiCloud support portal:**

FortiGates can be registered with the Register More button in the Products views. For details, see Registering assets in the FortiCloud Account Services Asset Management guide.

<!-- page 46 -->

### Bypassing FortiCare registration

By default, FortiGates with new BIOS are set to FortiCare registration level 2 in the BIOS, and you must register the device to FortiCare before you can access the GUI. However, you can use the BIOS menu to manually set the FortiCare registration level to 1, and then you can bypass FortiCare registration in the GUI.

**To change the FortiCare registration level:**

**1.** Using the console cable, connect the FortiGate unit’s console port to the serial communications (COM) port on your management computer. See Connecting to the CLI on page 80. **2.** Hard reboot the FortiGate. **3.** Press a key to interrupt the boot process when prompted:

```
Boot up, boot device capacity: 28626MB.
Press any key to display configuration menu...
```

**4.** Enter `I` to access `System configuration and information`.

```
[C]:
      Configure TFTP parameters.
[R]:
      Review TFTP parameters.
[T]:
      Initiate TFTP firmware transfer.
[F]:
      Format boot device.
[B]:
      Boot with backup firmware and set as default.
[I]:
      System configuration and information.
[Q]:
      Quit menu and continue to boot.
[H]:
      Display this list of options.
```

**5.** Enter `C` to access `Set FortiCare registration`.

```
Enter C,R,T,F,B,I,Q,or H:
[S]:
      Set serial port baudrate (will take effect on next boot).
[R]:
      Set restricted mode.
[T]:
      Set menu timeout.
[U]:
      Set security level.
[C]:
      Set FortiCare registration.
[I]:
      Display system information.
[E]:
      Reset system configuration.
[M]:
      Display SPD information.
[Q]:
      Quit menu and continue to boot.
[H]:
      Display this list of options.
```

**6.** Enter `1` to set `Not Enforce`.

```
Enter S,R,T,U,C,I,E,M,Q,or H:
[1]:
      Not Enforce
[2]:
      Enforce
Enter FortiCare registration setting [2]: 1
```

<!-- page 47 -->
**To bypass FortiCare registration in the GUI after setting FortiCare registration Level to 1 in the BIOS:**

**1.** Ensure the FortiGate has the correct networking configuration to reach the internet, such as receiving IP and gateway addresses from DHCP. See Configuring basic settings on page 49. **2.** Log in to the FortiOS GUI. The *Register with FortiCare* dialog box is displayed:

**3.** Click *Later* to proceed without registering the FortiGate to FortiCare. The *FortiGate Setup* wizard is displayed.

**4.** Click *Begin* to continue. See also Completing the FortiGate Setup wizard on page 47.

## Completing the FortiGate Setup wizard

After logging in to FortiOS, meeting the password policy requirements, and registering the FortiGate to FortiCare (on some FortiGate models this is required), the *FortiGate Setup* wizard displays.

After the *FortiGate Setup* wizard, a FortiOS video is displayed to help you get familiar with the product.

**To complete the FortiGate Setup wizard:**

**1.** Connect to the FortiGate GUI. The FortiGate Setup wizard appears and includes some or all of the following: **a.** *Register with FortiCare* **b.** *Migrate Config with FortiConverter*

<!-- page 48 -->

**c.** *Automatic Patch Upgrades* **d.** *Dashboard Setup* **e.** *Change Your Password* **f.** *Initial Policy Configuration* The *Initial Policy Configuration* step is only available for Desktop models and the FG-100F/200E series. Completed steps are grayed out. For example, the *Register with FortiCare* step and *Change your Password* steps are grayed out when complete. Starting in FortiOS 7.6.5, the password policy is enabled and enforced after first login, and your password must meet the policy requirements. See Password policy on page 4183 for more information.

**2.** Click *Begin* to start the *FortiGate Setup* wizard. **3.** If applicable, register the FortiGate to FortiCare, and click *OK*. See Registering FortiGate on page 41. Click *Later* to skip this step and proceed to the next step. The *Migrate Config with FortiConverter* page is displayed. **4.** Click *Convert* to migrate a configuration from another device to FortiGate using FortiConverter. Click *Later* to skip this step and proceed to the next step. Enable *Don't show again* to disable this option. The *Automatic Patch Upgrades* page is displayed. **5.** Decide whether to enable automatic patch upgrades, and click *OK*. The *Dashboard Setup* page is displayed. **6.** Choose what dashboards to display by default in FortiOS, and click *OK*. The *Initial Policy Configuration* page is displayed for newly deployed FortiGate devices without a firewall policy. **7.** Choose whether to create a default outbound firewall policy:

- Select *Create outbound firewall policy for these interfaces* and click *Create Policy* to create a default policy. Go to *Policy & Objects > Firewall Policy* to view the new policy in the GUI.

- Select *Do not create firewall policy now* and click *Save* to skip this step. See also Configuring a firewall policy on page 53.

<!-- page 49 -->

The option can be disabled, so it no longer appears in the FortiGate Setup wizard:

```
conf system global
    set gui-initial-firewall-policy-setup disable
end
```

The *FortiGate Setup* is complete, and the FortiOS GUI is displayed. **8.** A FortiOS 8.0 What's new video is presented. Watch the video, and then click *OK* to proceed.

## Configuring basic settings

Complete the following basic settings on the FortiGate to get the device up and running, if not completed already:

**1.** Plan interface usage for MGMT, WAN, and LAN access, and configure the interfaces. See Planning and configuring the MGMT, WAN, and LAN interfaces on page 49. Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports on page 138 for more information. **2.** Configure the default route. See Configuring the default route on page 52. **3.** Configure the hostname if not done when completing the *FortiGate Setup* wizard. See Configuring the hostname on page 52. **4.** Ensure internet and FortiGuard connectivity. See Ensuring internet and FortiGuard connectivity on page 53. **5.** Use the default certificate for HTTPs administrative access. See Using the default certificate for HTTPS administrative access on page 53.

After configuring the basic settings, the FortiGate can access the internet and communicate with FortiGuard. Next, you can register the FortiGate with Fortinet. See Registering FortiGate on page 41. Firewall policies are also ready to be configured using the WAN and LAN interfaces.

### Planning and configuring the MGMT, WAN, and LAN interfaces

On a typical deployment where the FortiGate NGFW is configured as an edge firewall, the administrator typically sets up access control between the LAN and WAN interface, and permanent management access either through in-band management or out-of-band management. The following sections outline steps to plan and configure your management, WAN, and LAN interfaces

<!-- page 50 -->

### Management access

So far the new FortiGate setup has been completed over a management interface, which is either a dedicated MGMT port named MGMT or MGMT1 or a port on the internal switch interface.

What interface to use for FortiGate management can depend on the FortiGate model. Some FortiGate models have a dedicated MGMT interface and some do not:

- Mid-size and high-end FortiGate models typically have a dedicated MGMT interface, and you can use the MGMT interface for FortiGate management. There is also a separate management network for accessing the FortiGate and other devices on the network. This is called out-of-band management.

- Desktop FortiGate models typically do not have a dedicated MGMT interface. In this case, you might be using the Internal or LAN interface for FortiGate management. There is no dedicated management network, and the management traffic is shared with internal traffic. This is called in-band management.

Following is a summary of what FortiGate models typically support in-band and out-of-band management:

| **FortiGate model** | **MGMT interface** | **In-band management** | **Out-of-band** **management** |
|---|---|---|---|
| Desktop models | No | Recommended | Not supported* |
| Mid-size models | Yes | Supported | Recommended |
| High-end models | Yes | Supported | Recommended |

*Although natively the FortiGate does not support out-of-band management, you can pick an unused interface and configure it as a dedicated interface for out-of-band management.

### WAN interface

Similar to the management interface, some models have an interface labelled WAN, WAN1, or WAN2, and other models do not. On models with dedicated WAN interface(s), the interfaces are also configured as DHCP clients. Therefore, if a DHCP server is present in the WAN network that points to the correct internet gateway, then internet access is available without further configuration.

On models without dedicated WAN interfaces, or in situations where you choose to configure the WAN interface statically, select an interface for WAN access. Connect the interface to your upstream router, L3 switch, or modem. Then use the following steps to configure your WAN interface.

Starting in FortiOS 7.6.5, some FortiGate models with two WAN interfaces have a default SD-WAN configuration. See Default SD-WAN configuration on FortiGate models with two WAN ports on page 138 for more information.

**To configure a WAN interface in the GUI:**

**1.** Go to *Network > Interfaces*. Select an interface and click *Edit*. **2.** (Optional) Enter an *Alias*, such as WAN. **3.** In the *Address* section, enter the *IP/Netmask*. **4.** In *Administrative Access* section, select the access options as needed. For a WAN interface, it is recommended to only allow *PING*. **5.** Click *OK*.

<!-- page 51 -->

**To configure a WAN interface in the CLI:**

```
config system interface
    edit "port2"
        set ip 203.0.113.99 255.255.255.0
        set allowaccess ping
        set alias "WAN"
    next
end
```

### LAN interface

On desktop and some mid-range models, a set of ports are grouped together by default in virtual switch mode for LAN access. The virtual switch interface may be called internal or lan, and it helps facilitate connecting endpoints directly to the FortiGate on the same L2 switching network.

Endpoints connected this way will also share the same access control configured for the internal or lan interface.

On models that lack a default LAN interface, or when you choose to configure a LAN interface manually, select an interface for LAN access. Connect this interface to an internal switch that connects to your LAN network. Then use the following steps to configure your LAN interface.

**To configure a LAN interface in the GUI:**

**1.** Go to *Network > Interfaces*. Select an interface and click *Edit*. **2.** (Optional) Enter an *Alias*, such as LAN. **3.** In the *Address* section, enter the *IP/Netmask*. **4.** In *Administrative Access* section, select the access options as needed, such as *PING*. For in-band management, you may also want to allow administrative access for HTTPS and SSH. **5.** Optionally, enable *DHCP Server* and configure as needed. **6.** Click *OK*.

**To configure a LAN interface in the CLI:**

```
config system interface
  edit "port1"
    set ip 192.168.10.99 255.255.255.0
    set allowaccess ping https ssh
    set alias "LAN"
  next
end
config system dhcp server
    edit 1
        set dns-service default
        set default-gateway 192.168.10.99
        set netmask 255.255.255.0
        set interface "port1"
        config ip-range
            edit 1
                set start-ip 192.168.10.2
                set end-ip 192.168.10.254
            next
        end
    next
end
```

<!-- page 52 -->
### Configuring the default route

Setting the default route enables the FortiGate to route traffic through this interface and default gateway when no specific routes are found for a particular destination. The gateway address should be your upstream router or L3 switch that the FortiGate is connected to. Set the interface to be the WAN interface that the gateway is connected to.

If the WAN interface uses DHCP for address assignment, the default route may already be learned from the DHCP server, and this step is not needed.

**To configure the default route in the GUI:**

**1.** Go to *Network > Static Routes* and click *Create New*. **2.** Leave the destination subnet as *0.0.0.0/0.0.0.0*. This is known as a default route, since it would match any IPv4 address. **3.** Enter the *Gateway Address*. **4.** Select an *Interface*. **5.** Click *OK*.

**To configure the default route in the CLI:**

```
config router static
    edit 0
        set gateway 203.0.113.1
        set device port2
    next
end
```

### Configuring the hostname

Setting the FortiGate’s hostname assists with identifying the device, and it is especially useful when managing multiple FortiGates. Choose a meaningful hostname as it is used in the CLI console, SNMP system name, device name for FortiGate Cloud, and to identify a member of an HA cluster.

**To configure the hostname in the GUI:**

**1.** Go to *System > Settings*. **2.** Enter a name in the *Host name* field. **3.** Click *Apply*.

<!-- page 53 -->

**To configure the hostname in the CLI:**

```
config system global
    set hostname 200F_YVR
end
```

### Ensuring internet and FortiGuard connectivity

This step is not necessary for the configuration; however, it is necessary in order to keep your FortiGate up to date against the latest threats. Updates are provided to FortiGates that are registered and make a request to the FortiGuard network to verify if there are any more recent definitions.

Use `execute ping <domain.tld>` to ensure the DNS resolution is able to resolve the following FortiGuard servers:

- fds1.fortinet.com

- service.fortiguard.net

- update.fortiguard.net

You also need to ensure the necessary ports are permitted outbound in the event your FortiGate is behind a filtering device. Refer to the Ports and Protocols document for more information.

### Using the default certificate for HTTPS administrative access

By default, the FortiGate uses the Fortinet_GUI_Server certificate for HTTPS administrative access. Administrators should download the CA certificate and install it on their PC to avoid warnings in their browser. See Using the default certificate for HTTPS administrative access on page 4282 for more information.

## Configuring a firewall policy

When devices are behind FortiGate, you must configure a firewall policy on FortiGate to grant the devices access to the internet. In other words, a firewall policy must be in place for any traffic that passes through a FortiGate.

You may have created the default outbound firewall policy while completing the FortiGate Setup wizard, which includes an *Initial Policy Configuration* step for newly deployed FortiGate devices with no firewall policy. See Completing the FortiGate Setup wizard on page 47 for details.

**To create a firewall policy in the GUI:**

**1.** Go to *Policy & Objects > Firewall Policy*. **2.** Click *Create New*. The *New Policy* pane is displayed. **3.** Enter a *Name* and configure the following necessary settings:

| **Field** | **Value** |
|---|---|
| Schedule | always |
| **Field** | **Value** |
| Action | ACCEPT |
| Incoming Interface | LAN (port1) |
| Outgoing Interface | WAN (port2) |
| Source | Source IPv4 address name and address group names |
| Destination | Destination IPv4 address name and address group names |
| Service | All |

<!-- page 54 -->

**4.** Click *Save*.

## Backing up the configuration

Once you successfully configure the FortiGate, it is extremely important that you back up the configuration. In some cases, you may need to reset the FortiGate to factory defaults or perform a firmware upload, which will erase the existing configuration. In these instances, the configuration on the device must be recreated unless a backup can be used to restore it.

You can back up the configuration in FortiOS or YAML format. You have the option to save the configuration file in FortiOS format to various locations including the local PC and USB key.

**To back up the configuration using the GUI:**

**1.** Click on the admin user name in the upper right-hand corner of the screen and select *Configuration >* *Backup*. **2.** If VDOMs are enabled, indicate whether the scope of the backup is the entire FortiGate configuration (*Global*) or only a specific VDOM configuration (*VDOM*). If backing up a VDOM configuration, select the VDOM name from the list. **3.** Select the *Security option*: *Encrypt sensitive information only*, *Encrypt entire configuration file*, or *Mask* *sensitive information*. **4.** Enter a password, and enter it again to confirm it. This password will be required to restore the configuration. This option is not available if *Security option* is *Mask sensitive information*. **5.** Select the backup destination. The *USB Disk* option will not be available if no USB drive is inserted in the USB port. You can also backup to the FortiManager using the CLI. **6.** Select the file format: *FortiOS* or *YAML*. **7.** Click *OK*. **8.** When prompted, select a location on the PC or USB disk to save the configuration file. The configuration file will have a .conf or .yaml extension.

<!-- page 55 -->

## Troubleshooting your installation

If your FortiGate does not function as desired after installation, try the following troubleshooting tips:

**1. Check for equipment issues** Verify that all network equipment is powered on and operating as expected. Refer to the QuickStart Guide for information about connecting your FortiGate to the network. **2. Check the physical network connections** Check the cables used for all physical connections to ensure that they are fully connected and do not appear damaged, and make sure that each cable connects to the correct device and the correct Ethernet port on that device. **3. Verify that you can connect to the internal IP address of the FortiGate** Connect to the GUI from the FortiGate’s internal interface by browsing to its IP address. From the PC, try to ping the internal interface IP address; for example, `ping 192.168.1.99`. If you cannot connect to the internal interface, verify the IP configuration of the PC. If you can ping the interface but can't connect to the GUI, check the settings for administrative access on that interface. Alternatively, use SSH to connect to the CLI, and then confirm that HTTPS has been enabled for Administrative Access on the interface. **4. Check the FortiGate interface configurations** Check the configuration of the FortiGate interface connected to the internal network (under *Network* *> Interfaces*) and check that *Addressing mode* is set to the correct mode. **5. Verify the security policy configuration** Go to *Policy & Objects > Firewall Policy* and verify that the internal interface to Internet-facing interface security policy has been added and is located near the top of the policy list. Check the *Active Sessions* column to ensure that traffic has been processed (if this column does not appear, right-click on the table header and select *Active Sessions*). If you are using NAT mode, check the configuration of the policy to make sure that *NAT* is enabled and that *Use Outgoing Interface Address* is selected. **6. Verify the static routing configuration** Go to *Network > Static Routes* and verify that the default route is correct. Go to *Monitor > Routing Monitor* and verify that the default route appears in the list as a static route. Along with the default route, you should see two routes shown as *Connected*, one for each connected FortiGate interface. **7. Verify that you can connect to the Internet-facing interface’s IP address** Ping the IP address of the Internet-facing interface of your FortiGate. If you cannot connect to the interface, the FortiGate is not allowing sessions from the internal interface to Internet-facing interface. Verify that PING has been enabled for *Administrative Access* on the interface. **8. Verify that you can connect to the gateway provided by your ISP** Ping the default gateway IP address from a PC on the internal network. If you cannot reach the gateway, contact your ISP to verify that you are using the correct gateway. **9. Verify that you can communicate from the FortiGate to the Internet** Access the FortiGate CLI and use the command `execute ping 8.8.8.8`. You can also use the `execute` `traceroute 8.8.8.8` command to troubleshoot connectivity to the Internet. **10. Verify the DNS configurations of the FortiGate and the PCs** Check for DNS errors by pinging or using traceroute to connect to a domain name; for example: `ping` `www.fortinet.com`. If the name cannot be resolved, the FortiGate or PC cannot connect to a DNS server and you should confirm that the DNS server IP addresses are present and correct. **11. Confirm that the FortiGate can connect to the FortiGuard network**

<!-- page 56 -->

Once the FortiGate is on your network, you should confirm that it can reach the FortiGuard network. First, check the *Licenses* widget to make sure that the status of all FortiGuard services matches the services that you have purchased. Go to *System > FortiGuard*, and, in the Filtering section, click *Test Connectivity*. After a few minutes, the GUI should indicate a successful connection. Verify that your FortiGate can resolve and reach FortiGuard at `service.fortiguard.net` by pinging the domain name. If you can reach this service, you can then verify the connection to FortiGuard servers by running the command `diagnose debug rating`. This displays a list of FortiGuard IP gateways you can connect to, as well as the following information:

- `Weight`: Based on the difference in time zone between the FortiGate and this server

- `RTT`: Return trip time

- `Flags`: D (IP returned from DNS), I (Contract server contacted), T (being timed), F (failed)

- `TZ`: Server time zone

- `Curr Lost`: Current number of consecutive lost packets

- `Total Lost`: Total number of lost packets **12. Use FortiExplorer Go if you cannot connect to the FortiGate over Ethernet** If you cannot connect to the FortiGate GUI or CLI, you may be able to connect using FortiExplorer Go. Refer to the FortiExplorer Go User Guide for more details. **13. Contact Fortinet Support for assistance**

If you require further assistance, visit the Fortinet Support website.
