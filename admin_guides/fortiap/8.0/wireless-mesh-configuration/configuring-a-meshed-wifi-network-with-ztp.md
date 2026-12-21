---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Wireless mesh configuration"
title: "Configuring a meshed WiFi network with ZTP"
pages: [308, 315]
---

# Configuring a meshed WiFi network with ZTP

<!-- page 308 -->

On FortiAP 7.6.3 and later, you can configure mesh leaf FortiAPs using zero-touch provisioning (ZTP), enabling them to automatically detect the FortiGate through the default mesh link using predefined mesh settings.

The default mesh-backhaul SSID, `default-mesh`, is used to establish a basic mesh connection with FortiAP devices that are using the default configuration.

<!-- page 309 -->

```
config wireless-controller vap
  edit "default-mesh"
    set mesh-backhaul enable
    set ssid "fortinet.mesh.root"
    set security wpa3-sae
    set pmf enable
    set sae-h2e-only enable
    set schedule "always"
    set sae-password ********
  next
end
```

You can configure your root FortiAP devices to broadcast the `default-mesh` SSID through the FortiAP profile or on individual FortiAP devices.

The default value of `ssid` and `sae-password` are identical to the default mesh settings on the corresponding FortiAP.

In FortiAP devices running FortiAP 7.6.3 or later, the default values for `MESH_AP_TYPE` is set to `2`, which means the FortiAP uses Ethernet with mesh backup support as the communication type from backhaul to controller. When an Ethernet connection is not available, the FortiAP will automatically scan for available mesh-backhaul SSIDs and try to connect as a mesh leaf.

The default values of `MESH_AP_SSID` and `MESH_AP_PASSWD` remain the same and are identical to the FortiGate's `default-mesh` configuration. This ensures that mesh-leaf FortiAPs using the default configuration can connect to the mesh-root FortiAP and FortiGates that are also using the default configuration.

Once the leaf FortiAPs are connected and the default mesh network is established, you can then customize the mesh configurations during runtime.

**To configure a mesh network using default ZTP settings from the FortiAP profile - GUI:**

**1.** From the FortiGate, navigate to *WiFi & Switch Controller > FortiAP Profiles* and select the profile you want to apply to root FortiAPs. **2.** In the FortiAP profile, go to Mesh Setup and enable *Broadcast mesh provisioning SSID*.

<!-- page 310 -->

When enabled, the FortiAP automatically broadcasts the default mesh SSID that leaf FortiAPs can connect to for provisioning. **3.** When you are finished, click *OK*. **4.** Power on a new mesh-leaf FortiAP. It will automatically detect the FortiGate through the default mesh SSID. **5.** Once the mesh-leaf FortiAP is detected by the FortiGate, you can authorize it from the FortiGate.

**To configure a default mesh network using ZTP from the FortiAP profile - CLI:**

**1.** From the FortiGate CLI, enable `default-mesh-root` in the `wtp-profile` to automatically broadcast the default mesh SSID.

```
config wireless-controller wtp-profile
  edit "FAP432G-default"
    set default-mesh-root enable
  next
end
```

**2.** Power on a new mesh-leaf FortiAP. It will automatically detect the FortiGate through the default mesh SSID. **3.** Once the mesh-leaf FortiAP is detected by the FortiGate, you can authorize it from the FortiGate.

**To configure a mesh network using default ZTP settings from an individual FortiAP - GUI:**

You can also enable ZTP on an individual mesh root FortiAP instead of using a FortiAP profile.

**1.** From the FortiGate, navigate to *WiFi & Switch Controller > Managed FortiAPs* and select the root FortiAP you want to enable ZTP on. **2.** Enable *Override auto-mesh setup root* to override the FortiAP profile's mesh root SSID setting and then enable *Broadcast mesh provisioning SSID* to broadcast a default mesh SSID that leaf FortiAPs can connect to for provisioning.

<!-- page 311 -->

**3.** When you are finished, click *OK*. **4.** Power on a new mesh-leaf FortiAP. It will automatically detect the FortiGate through the default mesh SSID. **5.** Once the mesh-leaf FortiAP is detected by the FortiGate, you can authorize it from the FortiGate.

**To configure a mesh network using default ZTP settings from an individual FortiAP - CLI:**

**1.** From the FortiGate CLI, edit the individual root FortiAP you want to enable ZTP on. **2.** Set `override-default-mesh-root` to enable to override the FortiAP profile's mesh root SSID setting, and then set `default-mesh-root` to `enable` to broadcast a default mesh SSID that leaf FortiAPs can connect to for provisioning.

```
config wireless-controller wtp
  edit "FP432GTF24003149"
    set wtp-profile "FAP432G-default"
    set override-default-mesh-root enable
    set default-mesh-root enable
  next
end
```

**3.** Power on a mesh-leaf FortiAP. It will automatically detect the FortiGate through the default mesh SSID.

<!-- page 312 -->

**4.** Once the mesh-leaf FortiAP is detected by the FortiGate, you can authorize it from the FortiGate.

## Configuring a custom wireless mesh connection

Once a mesh-leaf FortiAP has connected to a mesh-root FortiAP and FortiGate, you can change the mesh connection during runtime. For example, can you configure a custom mesh-backhaul SSID with a stronger passphrase.

**To deploy a custom wireless mesh connection - GUI:**

**1.** Go to*WiFi & Switch Controller > Managed FortiAP* and ensure that a mesh-root FortiAP is broadcasting the default mesh SSID and that a second mesh-leaf FortiAP is connected to it via the default SSID.

**2.** Go to*WiFi & Switch Controller > SSIDs* and create a new mesh SSID (for example, *customized-mesh*). **3.** Go to *WiFi & Switch Controller > FortiAP Profiles* and select the root FortiAP profile. **4.** Under the FortiAP radios, go to *SSIDs* and select *Manual* to broadcast the new mesh SSID.

**5.** When you are finished, click *OK*.

<!-- page 313 -->

**6.** Go to *WiFi & Switch Controller > FortiAP Profiles* and select the leaf FortiAP profile. **7.** Under *Mesh Setup*, enable *Apply leaf mesh SSID* and select the new mesh SSID.

**8.** When you are finished, click *OK*. **9.** The leaf FortiAP automatically reconnects to the root FortiAP and FortiGate through the new mesh link.

**To deploy a custom wireless mesh connection - CLI:**

You can customize the wireless mesh connection with the following CLI commands:

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    set apcfg-mesh [enable | disable]
    set apcfg-mesh-ap-type [ethernet | mesh | auto]
    set apcfg-mesh-ssid <string>
    set apcfg-mesh-eth-bridge [enable | disable]
  next
end
```

| set apcfg-mesh | Enable/disable the AP local mesh configuration (default = disable). |
|---|---|
| set apcfg-mesh-ap-type | Select the mesh AP uplink type (default = ethernet). • ethernet: Use ethernet uplink. |
|  | • mesh: Use mesh uplink. • auto: Ethernet with mesh backup support. |
| set apcfg-mesh-ssid | Enter the mesh SSID. |
| set apcfg-mesh-eth-bridge | Enable/Disable AP local mesh ethernet bridge (default = disable). |

<!-- page 314 -->

**1.** From the FortiGate CLI, create a new mesh SSID with a stronger passphrase.

```
config wireless-controller vap
  edit "production.mesh"
    set mesh-backhaul enable
    set ssid "production.mesh.network"
    set security wpa3-sae
    set pmf enable
    set sae-h2e-only enable
    set schedule "always"
    set sae-password ********
  next
end
```

**2.** Configure the root FortiAP to broadcast the new mesh SSID.

```
config wireless-controller wtp-profile
  edit "FAP432G-default"
    config radio-1
      set vap-all manual
      set vaps "production.mesh"
    end
    config radio-2
      set vap-all manual
      set vaps "production.mesh"
    end
    config radio-3
      set vap-all manual
      set vaps "production.mesh"
    end
  next
end
```

**3.** Configure the leaf FortiAP profile's `apcfg-mesh` settings and set `apcfg-mesh-ssid` to the new mesh SSID.

```
config wireless-controller wtp-profile
  edit "FAP231G-default"
    set apcfg-mesh enable
    set apcfg-mesh-ap-type auto
    set apcfg-mesh-ssid "production.mesh"
    set apcfg-mesh-eth-bridge enable
  next
end
```

The leaf FortiAP automatically reconnects to the root FortiAP and FortiGate through the new mesh link.

<!-- page 315 -->

**4.** Optionally, once the new mesh connection is established, you can disable the `default-mesh-root` on the root FortiAP profile to stop broadcasting the mesh SSID.

```
config wireless-controller wtp-profile
  edit "FAP432G-default"
    set default-mesh-root disable
  next
end
```

**To pre-deploy a large quantity of leaf FortiAPs with ZTP - CLI:**

In cases where you want to deploy a large quantity of leaf FortiAPs with a customized mesh SSID, you can pre-configure them ahead of time.

**1.** Configure the FortiGate to manage all leaf FortiAPs through a wired connection. **2.** From the FortiGate CLI, create the custom mesh SSID.

```
config wireless-controller vap
  edit "customized.mesh"
    set mesh-backhaul enable
    set ssid "customized.mesh.network"
    set security wpa3-sae
    set pmf enable
    set sae-h2e-only enable
    set schedule "always"
    set sae-password ********
  next
end
```

**3.** On the leaf FortiAP profile, enable the AP mesh configuration and set `apcfg-mesh-ssid` to the custom SSID you created.

```
config wireless-controller wtp-profile
  edit "FAP231F-default"
    set apcfg-mesh enable
    set apcfg-mesh-ap-type auto
    set apcfg-mesh-ssid "customized.mesh"
    set apcfg-mesh-eth-bridge enable
  next
end
```

**4.** The leaf FortiAP profile pushes the new customized mesh configuration to the leaf FortiAPs. You can then install the pre-configured leaf FortiAPs to your desired locations and power them on. The leaf FortiAPs will discover the customized mesh SSID and connect to the root FortiAP and FortiGate.
