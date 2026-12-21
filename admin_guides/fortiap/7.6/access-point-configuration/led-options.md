---
product: "FortiAP"
version: "7.6.8"
guide: "FortiWiFi and FortiAP Configuration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/2eef3613-d7cf-11f1-8c5a-8e4c95ff11ac/FortiWiFi_and_FortiAP-7.6.8-Configuration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortiap/7.6.8/fortiwifi-and-fortiap-configuration-guide"
chapter: "Access point configuration"
title: "LED options"
pages: [269, 270]
---

# LED options

<!-- page 269 -->

Optionally, the status LEDs on FortiAP can be kept dark. This is useful in dormitories, classrooms, hotels, medical clinics, and hospitals where lights can distract or annoy occupants.

On FortiGate, the LED state is controlled in the FortiAP Profile. By default the LEDs are enabled. The setting can be configured from the CLI and GUI.

For example, to disable the LEDs on FortiAP-221C units controlled by the FAP221C-default profile, enter:

```
config wireless-controller wtp-profile
   edit FAP221C-default
      set led-state disable
   end
```

To disable the LEDs from the GUI you must enable Advanced Wireless Features (see Advanced Wireless Features on page 190).

**1.** Once you enable Advanced Wireless Features, navigate to *WiFi & Switch Controller > Operation Profiles >* *FortiAP Profiles*. **2.** Select the profile you want. **3.** Under *Advanced Settings*, locate *LED usage* and disable the setting. **4.** When you are finished, click *OK*.

You can override the FortiAP Profile LED state setting on an individual FortiAP using the CLI. For example, to make sure the LEDs are disabled on one specific unit, enter:

```
config wireless-controller wtp
   edit FAP221C3X14019926
      set override-led-state enable
      set led-state disable
   end
```

The LED state is also controllable from the FortiAP unit itself. By default, the FortiAP follows the FortiAP Profile setting.

### LED schedules

Use the command below (`led-schedule`) to assign recurring firewall schedules for illuminating LEDs on the FortiAP. This entry is only available when `led-state` is enabled, at which point LEDs will be visible when at least one of the schedules is valid.

Separate multiple schedule names with a space, as configured under `config firewall schedule group` and `config firewall schedule recurring`.

<!-- page 270 -->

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
