---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "FortiSASE-Sovereign"
pages: [140, 143]
---

# FortiSASE-Sovereign

<!-- page 140 -->

FortiSASE-Sovereign is Fortinet’s sovereign SASE solution that offers a turnkey, private SASE service that ensures data remains within designated jurisdictions, while giving its customers complete control over their deployment locations, features, and infrastructure.

FortiOS supports FortiSASE-Sovereign licensing bundles for the FortiGate 91G and 901G devices.

FortiSASE-Sovereign dictates the FortiOS version requirement for the devices as outlined in the following documents:

- MSSP Quick Start Guide (for multi-tenants)

- Dedicated Instance Deployment Guide (for dedicated tenants)

After applying the FortiSASE-Sovereign license in FortiOS, the following restrictions apply:

- The *Policy & Objects* pane is restricted in the GUI, and the `config firewall` command is restricted in the CLI.

- The restore option is restricted in the GUI, and the `exec restore` command is restricted in the CLI.

With the FortiSASE-Sovereign license installed and activated, go to the FortiSASE-Sovereign portal to complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. Completion of the FortiSASE-Sovereign onboarding process enables sovereign SASE in FortiOS and further restricts the FortiOS GUI and CLI:

- All administrator sessions are logged out of FortiOS.

- The *Network Interfaces* pane becomes read-only in the GUI.

- Configurations can no longer be restored to FortiOS using the GUI and CLI.

<!-- page 141 -->

After applying the license and completing the FortiSASE-Sovereign onboarding process, use FortiSASE-Sovereign to manage FortiGate configurations.

Do not manually enable sovereign SASE in FortiOS because it will cause the FortiSASE-Sovereign onboarding process to fail.

```
config system sov-sase
    set status enable
end
```

## Enabling FortiSASE-Sovereign

**To enable FortiSASE-Sovereign in the GUI:**

**1.** In FortiOS, apply the FortiSASE-Sovereign license. **2.** Verify the license is activated by going to *System > FortiGuard* to see the *Fortinet Sovereign SASE* license status.

**3.** In the FortiSASE-Sovereign portal, complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. The onboarding process enables sovereign SASE on FortiOS. All admin sessions are logged out of FortiOS, and a confirmation dialog box is displayed:

**4.** In FortiOS, click *Confirm*. The FortiOS GUI and CLI become restricted.

<!-- page 142 -->

**5.** Use FortiSASE-Sovereign portal for FortiGate configuration.

**To enable FortiSASE-Sovereign in the CLI:**

**1.** In FortiOS, apply the FortiSASE-Sovereign license. **2.** In the FortiSASE-Sovereign portal, complete the onboarding process. See Log on to FortiSASE-Sovereign for more information. The onboarding process enables sovereign SASE on FortiOS.

```
config system sov-sase
    set status enable
end
```

All admin sessions are logged out of FortiOS, and the CLI becomes read-only, except for the following commands:

```
config system cloud-service
config system sdn-vpn
config system sov-sase
```

## Disabling FortiSASE-Sovereign

Disabling sovereign SASE forces a factory reset of the FortiGate.

**To disable FortiSASE-Sovereign:**

```
config system sov-sase
    set status disable
end
Sovereign SASE status will be disabled and the system will be reset to factory default state.
Do you want to continue?
```

## Supporting custom FortiGate LAN extension controller port with FortiSASE-Sove...

Administrators can customize the port used by a FortiGate LAN extension to communicate with a FortiGate Access Controller such as a Security PoP configured with FortiSASE-Sovereign. This can be achieved by customizing the LAN extension controller port within the LAN extension VDOM:

```
config vdom
    edit lan-ext
        config system settings
            set vdom-type lan-extension
            set lan-extension-controller-addr "1.1.1.10"
            set lan-extension-controller-port 5246
            set ike-port 4500
        end
    next
end
```

<!-- page 143 -->
By default, the LAN extension controller port is set to the well-known CAPWAP port of UDP port 5246 for control plane traffic. In most deployments, this controller port can be left unchanged. However, the following cases require this port to be changed:

- UDP port 5246 is blocked in the ISP network or internal network.

- A firewall in front of the FortiGate Access Controller is performing NAT or port forwarding and requires changing the UDP port.

- A customized port is required to meet certain deployment requirements.

On the FortiGate Access Controller, this port can be customized accordingly as follows:

```
config system global
    set wireless-controller enable
    set wireless-controller port 5246
end
```

Because `set wireless-controller port` is a global setting, it also affects communication with other managed devices that use CAPWAP, including FortiAP, FortiExtender, and FortiSwitch devices and not just FortiGate LAN extension devices. Changing this setting requires the non-trivial effort of reconfiguring the CAPWAP control port on those managed devices. To avoid widespread impact caused by changing the CAPWAP control plane port for the entire FortiGate deployment, an alternative approach is to keep the default CAPWAP control port set to UDP port 5246 and use NAT/port forwarding on a firewall to forward LAN extension control plane traffic from a custom port to the default UDP port 5246 when the FortiGate is behind the NAT on the firewall LAN side. In either case, this setting has a wide impact on a FortiGate deployment and its managed CAPWAP devices. Before this setting is changed, it is strongly recommended that the administrator thoroughly review its usage with careful consideration. When deploying this change, the administrator must schedule the appropriate maintenance windows, since they will impact end users.
