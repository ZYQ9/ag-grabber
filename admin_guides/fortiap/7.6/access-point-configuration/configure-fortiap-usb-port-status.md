---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Configure FortiAP USB port status"
pages: [276, 278]
---

# Configure FortiAP USB port status

<!-- page 276 -->

You can enable or disable the USB port on applicable FortiAP models provided the FortiAP is operating in Full Power mode. If the FortiAP lacks sufficient power supply to operate in Full Power mode, the USB is enforced to turn off.

**CLI commands:**

```
conf wireless-controller wtp-profile
  edit <name>
    set usb-port {enable | disable}
  next
end
```

By default, `usb-port` is set to `enable`.

**To configure the FortiAP USB port status:**

**1.** From the FortiGate, set the USB port status on a FortiAP profile:

```
config wireless-controller wtp-profile
  edit FAP231G-default
    set usb-port enable
  next
end
```

**2.** Apply the FortiAP profile to a FortiAP:

```
config wireless-controller wtp
  edit "FP231GTF23046245"
    set wtp-profile FAP231G-default
  next
end
```

<!-- page 277 -->
**To verify the FortiAP USB port status:**

**1.** Check that the USB port status matches the configurations you applied.

```
diag wireless-controller wlac -c wtp FP231GTF23046245 | grep usb
    usb port
                     : enabled(enabled from AC)
    usb port oper
                     : enabled
```

**2.** From the FortiAP, check the profile is successfully applied and that the AP is operating in full power mode.

```
FortiAP-231G # cw_diag power
Power Detection Data: dc=0 ps1=1 af1=0 at1=1 psv1=0 bt1=0 ps2=0 af2=0 at2=0 psv2=0 bt2=0
                      Budget lldp 0,0 poe 25,0 (dc=99 af=13 at=25 psv=60 bt=50 full=24.9
low=24.9)
Current
          Power Mode: full (2)
                                Oper Power Mode: full (2)
    Radio 1: MaxTxpower 50 TxChainMask 0x03 RxChainMask 0x03
    Radio 2: MaxTxpower 50 TxChainMask 0x03 RxChainMask 0x03
    Radio 3: MaxTxpower 50 TxChainMask 0x03 RxChainMask 0x03
        USB: enabled
full:usb,txpower full; low:txpower 17,disable radio-3
```

**3.** Use the `wcfg` command to show the USB port status.

```
FortiAP-231G # wcfg | grep usb
    usb port
                         : enabled(enabled from AC)
    usb port oper
                         : enabled
```

**4.** Verify that you can successfully plug in a USB device to the FortiAP.

<!-- page 278 -->
