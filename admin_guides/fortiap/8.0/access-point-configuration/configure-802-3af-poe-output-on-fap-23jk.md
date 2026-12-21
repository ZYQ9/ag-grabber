---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "Configure 802.3af PoE output on FAP-23JK"
pages: [299, 301]
---

# Configure 802.3af PoE output on FAP-23JK

<!-- page 299 -->

On select FortiAP models such as FortiAP-23JK, you can configure the LAN 3 PSE port to enable 802.3af PoE output when the AP is powered through 802.3at. This enables the AP to provide 802.3af PoE to another device through the PSE port.

The FortiAP must be running firmware version 7.6.5 or later to support this feature.

The PoE mode can be configured through the FortiAP profile.

```
config wireless-controller wtp-profile
  edit "23JK"
    set poe-mode [auto | full | high | high-pse | low]
  next
end
```

| `poe-mode` | Configure PoE power mode (default = `auto`). • `auto`: Automatically detect the PoE mode. • `full`: Use full power mode. • `high`: Use high power mode. • `high-pse`: Use high power mode with PSE-OUT. • `low`: Use low power mode. |
|---|---|

The PoE model can also be configured on the FortiAP using the FortiAP value `POE_MODE`.

```
FortiAP-23JK # cfg -a POE_MODE=?
Options: [0(Auto detect), 1(802.3af), 2(802.3at), 3(Power adapter only), 4(Controlled by AC), 5
(full), 6(high), 7(low), 8(high-pse)]
```

**To enable 802.3af on a supported FortiAP powered over 802.3at:**

**1.** From the FortiGate, set the `poe-mode` to `high-pse` in the FortiAP-23JK profile.

```
config wireless-controller wtp-profile
    edit "23JK"
        config platform
            set type 23JK
        end
        config lan
            set port3-mode bridge-to-wan
        end
        set poe-mode high-pse
        end
    next
end
```

<!-- page 300 -->
**2.** On a FortiAP-23JK running FortiAP firmware version 7.6.5 or later, you can either change `POE_MODE` to `4`, meaning the value is determined by the AP Controller, or change `POE_MODE` to `8` to manually configure the AP device to `high-pse`.

```
cfg -a POE_MODE=4
cfg -c
```

**3.** From the FortiGate, verify that the PoE status has been successfully changed.

```
# diagnose wireless-controller wlac -c wtp FP23JKTY25000224
… …
    poe mode
                     : high-pse(high-pse from AC)
    poe-mode-oper
                     : high-pse
… …
```

When `high-pse` mode is enabled, all radios will be disabled.

**4.** From the FortiAP, verify the PoE status has been successfully changed.

```
# cw_diag
power
Controller PowerMode: high-pse
Power Detection Data: dc=0 ps1=1 af1=0 at1=1 psv1=0 bt1=0 ps2=0 af2=0 at2=0 psv2=0 bt2=0
                      Budget lldp 0,0 poe 25,0 (dc=99 af=13 at=25 psv=60 bt=50 full=27.0
low=24.9)
Current
          Power Mode: high-pse (5)  Oper Power Mode: high-pse (5)
    Radio 1: MaxTxpower 34 TxChainMask 0x03 RxChainMask 0x03
    Radio 2: MaxTxpower 34 TxChainMask 0x03 RxChainMask 0x03
    Radio 3: MaxTxpower  0 TxChainMask 0x03 RxChainMask 0x03
        USB: N/A
        PSE: enabled
full:pse,all radios; high:all radios; high_pse:pse,disable all radios; low:disable all radios
```

<!-- page 301 -->
