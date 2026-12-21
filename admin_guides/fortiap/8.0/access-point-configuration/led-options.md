---
product: "FortiAP"
version: "8.0.1"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/315bc83e-9a5a-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-8.0.1-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/8.0.1/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "LED options"
pages: [291, 292]
---

# LED options

<!-- page 291 -->

You can disable LED lights on FortiAPs or configure them to follow a firewall schedule.

## Disabling LED lights

Optionally, the status LEDs on FortiAP can be kept dark. This is useful in dormitories, classrooms, hotels, medical clinics, and hospitals where lights can distract or annoy occupants.

On FortiGate, the LED state is controlled in the FortiAP Profile. The LED state is also controllable from the individual FortiAP unit itself. By default, the FortiAP follows the FortiAP Profile setting.

**To disable the LEDs - GUI**

**1.** Enable Advanced Wireless Features (see Advanced Wireless Features on page 206). **2.** Navigate to *WiFi & Switch Controller > Operation Profiles > FortiAP Profiles*. **3.** Select the profile you want. **4.** Under *Advanced Settings*, locate *LED usage* and disable the setting. **5.** When you are finished, click *OK*.

**To disable the LEDs - CLI**

```
config wireless-controller wtp-profile
  edit FAP221C-default
    set led-state disable
  end
```

**To override the FortiAP Profile LED state on an individual FortiAP - CLI**

```
config wireless-controller wtp
  edit FAP221C3X14000000
    set override-led-state enable
    set led-state disable
  end
```

## LED schedules

You can to assign recurring firewall schedules for illuminating LEDs on the FortiAP. This entry is only available when `led-state` is enabled, at which point LEDs will be visible when at least one of the schedules is valid.

Separate multiple schedule names with a space, as configured under `config firewall schedule group` and `config firewall schedule recurring`.

<!-- page 292 -->

**To configure LED schedules - GUI:**

**1.** Once you enable Advanced Wireless Features, navigate to *WiFi & Switch Controller > Operation Profiles >* *FortiAP Profiles*. **2.** Select the profile you want. **3.** Under *Advanced Settings*, locate *LED usage* and enable the setting. **4.** Click the LED usage field and select the schedules you want to associate LED illumination with. **5.** When you are finished, click *OK*.

**Syntax**

```
config wireless-controller wtp-profile
   edit {name}
      set led-state {enable | disable}
      set led-schedules <name>
   next
end
```
