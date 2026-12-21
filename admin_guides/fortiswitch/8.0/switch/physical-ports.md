---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Switch"
title: "Physical ports"
pages: [147, 200]
---

# Physical ports

<!-- page 147 -->

This section covers how to configure ports;

- Physical port settings on page 147

- Switched interfaces on page 164

- Dynamic MAC address learning on page 165

- Layer-2 table on page 169

- Loop guard on page 183

- TFTP network port on page 169

- TFTP network port on page 169

- Link aggregation groups on page 171

- MCLAG on page 174

- Multi-stage load balance on page 180

- Unicast hashing on page 183

## Physical port settings

The following sections describe the configuration settings that are associated with FortiSwitch physical ports:

<!-- page 148 -->

- Configuring general port settings on page 148

- Configuring flow control, priority-based flow control, and ingress pause metering on page 150

- Detect-by-module speed detection on page 151

- Setting the port speed (auto-negotiation) on page 151

- Setting the port speed (FS-2048F) on page 152

- Configuring power over Ethernet on a port on page 154

- Energy-efficient Ethernet on page 157

- Diagnostic monitoring interface module status on page 158

- Configuring split ports on page 160

- Configuring QSFP low-power mode on page 163

- Configuring physical port loopbacks on page 163

- Configuring forward error correction on page 163

### Configuring general port settings

Using the GUI:

1. Go to Switch > Physical Ports. 2. Select the port to update and then select Edit. 3. Enter an optional description of the port in the Description field. 4. Select Up or Down for the Administrative Status. 5. Click Update to save your changes.

<!-- page 149 -->

Starting in FortiSwitchOS 8.0.0, you can edit multiple physical ports at the same time. If the items have different values, the differences are highlighted in purple. You must select or enter the value to be used for the purple elements. For example, in the following figure, the user wants to edit port3, port4, and port5, but the values for Flap Guard, Storm Control, and Security Mode are different. After these differences are resolved, the changes to the three ports can be saved.

Using the CLI:

```
config switch physical-port
   edit <port_name>
      set status {up | down}
      set description <string>
      set max-frame-size <bytes_int>
   next
end
```

General port settings include:

- `status`—Administrative status of the port

- `description`—Text description for the port

- `max-frame-size`—Maximum frame size in bytes. NOTE: For the FS-1xxE, FS-1xxF, and FS-110G-FPOE models, the `max-frame-size` command is under `config switch global`.

<!-- page 150 -->

Refer to the FortiSwitch feature matrix for details about the maximum frame size for each FortiSwitch model.

### Configuring flow control, priority-based flow control, and ingress pause metering

Flow control allows you to configure a port to send or receive a “pause frame” (that is, a special packet that signals a source to stop sending flows for a specific time interval because the buffer is full). By default, flow control is disabled on all ports.

```
config switch physical-port
   edit <port_name>
      set flow-control {both | rx | tx | disable}
   end
```

Parameters enable flow control to do the following:

- `rx`—receive pause control frames

- `tx`—transmit pause control frames

- `both`—transmit and receive pause control frames

Priority-based flow control allows you to avoid frame loss by stopping incoming traffic when a queue is congested.

After you enable priority-based flow control, you then configure whether a port sends or receives a priority-based control frame:

```
config switch physical-port
   edit <port_name>
      set priority-based-flow-control enable
      set flow-control {both | rx | tx | disable}
   end
```

When priority-based flow control is disabled, 802.3 flow control can be used.

NOTE: Priority-based flow control does not support half-duplex speed. When FortiSwitch ports are set to autonegotiate the port speed (the default), priority-based flow control is available if the FortiSwitch model supports it. Lossless buffer management and traffic class mapping are not supported.

If you enable flow control to transmit pause control frames (with the `set flow-control tx` command), you can also use ingress pause metering to limit the input bandwidth of an ingress port. Because ingress pause metering stops the traffic temporarily instead of dropping it, ingress pause metering can provide better performance than policing when the port is connected to a server or end station. To use ingress pause metering, you need to set the ingress metering rate in kilobits and set the percentage of the threshold for resuming traffic on the ingress port.

```
config switch physical-port
   edit <port_name>
      set flow-control tx
      set pause-meter-rate <64–2147483647; set to 0 to disable>
      set pause-resume {25% | 50% | 75%}
   next
end
```

<!-- page 151 -->
For example:

```
config switch physical-port
   edit port29
      set flow-control tx
      set pause-meter-rate 900
      set pause-resume 50%
   next
end
```

### Detect-by-module speed detection

When you enable `detect-by-module` speed detection, the system reads information from the module and sets the port speed to the maximum speed that is advertised by the module (using the diagnostic monitoring interface [DMI]). If the system encounters a problem when reading from the module, it sets the default speed (the default value is platform specific). For example:

```
config switch physical-port
   edit "port25"
      set speed detect-by-module
   next
end
```

When `detect-by-module` sets the speed, the system creates a log entry noting this speed.

Detect-by-module speed detection is supported on 1/10G ports, but not on higher speed ports (such as 40G). Refer to the FortiSwitch feature matrix to see which FortiSwitch models support this feature.

### Setting the port speed (auto-negotiation)

By default, all of the FortiSwitch user ports are set to auto-negotiate the port speed. You can also manually set the port speed. The port speeds available differ, depending on the port and switch.

The `set speed 1000auto` command is required when FN-TRAN-GC is used with a FortiSwitch unit.

Using the GUI:

1. Go to Switch > Physical Ports and select the port. 2. Select Edit. 3. Select Auto-Negotiation or the appropriate port speed. 4. Select Update.

Using the CLI:

```
config switch physical-port
   edit <port>
      set speed {1000auto | 100full | 100half | 10full | 10half | 2500auto | 2500full | 5000auto |
           auto | 10000cr | 10000full | 10000sr | 1000full | 25000cr | 25000full | 25000sr |
           40000auto | 40000cr4 | 40000full | 40000sr4 | 100000cr4 | 100000full | 100000sr4 |
           detect-by-module}
   end
```

<!-- page 152 -->
### Viewing the detect-by-module configuration

To display the status of detect-by-module:

```
config switch physical-port
   edit port47
      show
   end
config switch physical-port
   edit "port47"
      set max-frame-size 16360
      set speed 10000full
    get
      name : port47
      description : (null)
      flow-control : both
      link-status : down
      lldp-transmit : disable
      max-frame-size : 16360
      port-index : 47
      speed : 10000full
      status : up
   end
```

### Setting the port speed (FS-2048F)

Ports 1 to port 48 have speeds of 1G, 10G, or 25G. The default speed is 25G.

To set the speed for the FS-2048F ports:

1. Specify the speed for a range of 12 ports on page 152.

2. Enable detect-by-module for each port on page 153.

### Specify the speed for a range of 12 ports

You can change the speed of 12 ports at the same time.

To specify the speed for a range of 12 ports:

```
config switch phy-mode
   set {port1-port12-phy-mode | port13-port24-phy-mode | port25-port36-phy-mode | port37-port48-phy-
         mode} {1G/10G | 25G}
end
```

For example:

```
config switch phy-mode
   set port1-port12-phy-mode 1G/10G
end
```

<!-- page 153 -->
### Enable detect-by-module for each port

For ports set to 1G or 10G with the `config switch phy-mode` command, you can configure the port speed as 1G or 10G using `detect-by-module`. For ports set to 25G with the `config switch phy-mode` command, you can only configure the port speed as 25G using `detect-by-module`.

To enable detect-by-module for each port:

```
config switch physical-port
   edit <port_name>
      set speed detect-by-module
   next
end
```

For example:

```
config switch physical-port
   edit port1
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port2
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port3
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port4
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port5
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port6
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port7
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port8
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port9
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port10
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port11
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
   edit port12
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
end
```

<!-- page 154 -->
### Configuring power over Ethernet on a port

You can enable PoE, configure dynamic guard band, and set the priority power allocation for a specific port.

The dynamic guard band is set automatically to the expected power of a port before turning on the port. So, when a PoE device is plugged in, the dynamic guard band is set to the maximum power of the device type based on the AF or AT mode. The AF mode DGB is 15.4 W, and the AT mode DGB is 36 W. When the FortiSwitch unit is fully loaded, the dynamic guard band prevents a new PoE device from turning on.

When power to PoE ports is allocated by priority, lower numbered ports have higher priority so that port1 has the highest priority. When more power is needed than is available, higher numbered ports are disabled first.

When power to PoE ports is allocated by first-come, first-served (FCFS), connected PoE devices receive power, but new devices do not receive power if there is not enough power.

If both priority power allocation and FCFS power allocation are selected, the physical port setting takes precedence over the global setting.

When you connect one PoE port to another PoE port, you must connect two PoE switches with fiber. If you have to connect two PoE ports together, you need to disable the PoE function on both ports before inserting the RJ45 cable. For example, use the `set poe-status disable` command under `config switch physical-port` for both ports before connecting them.

This section covers the following topics:

- Enabling or disabling PoE in the GUI on page 154

- Configuring PoE in the CLI on page 155

- Configuring perpetual PoE on page 156

- Determining the PoE power capacity on page 156

- Resetting the PoE power on page 156

- Displaying PoE information on page 157

### Enabling or disabling PoE in the GUI

1. Go to Switch > Physical Ports . 2. Select a port and then select Edit. 3. For the POE Status, select Enable or Disable. 4. Select a power priority for the port. You can select High Priority, Critical Priority, or Low Priority. If there is not enough power, power is allotted first to Critical Priority ports, then to High Priority ports, and then to Low Priority ports.

<!-- page 155 -->

5. Select Update.

### Configuring PoE in the CLI

```
config switch physical-port
   edit <port>
      set poe-status {enable | disable}
      set poe-port-mode {IEEE802_3AF | IEEE802_3AT}
      set poe-port-priority {critical-priority | high-priority | low-priority}
      set poe-pre-standard-detect {disable | enable}
   end
```

Starting in FortiSwitchOS 7.6.2, you can set the maximum amount of power on PoE ports to 30 W, 60 W, or the maximum amount of power for that port with the `set poe-max-power-mode {30W | 60W | class-based}` command:

- `30W`—The maximum amount of power on this port is 30 W.

- `60W`—The maximum amount of power on this port is 60 W.

NOTE: The FS-M426E-FPOE model can provide 60 W using the 802.3at standard with four wire pairs. However, it does not support the 802.3bt PoE standard, which is required by the latest FortiAP models.

- `class-based`—The maximum amount of power on this port is based on the class.

Starting in FortiSwitchOS 7.2.2, you can select how a FortiSwitch unit with PoE disconnects from a powered device with the `set poe-disconnection-type {AC | DC | DC-delay}` command.

- `AC`—AC disconnect.

- `DC`—DC disconnect.

- `DC-delay`—DC disconnect with an extra 500-millisecond delay.

The new command is available on the following FortiSwitch models:

- FS-224D-FPOE

- FS-224E-POE

- FS-248E-FPOE

- FS-248E-POE

- FS-424E-FPOE

- FS-424E-POE

- FS-M426E-FPOE

- FS-448E-FPOE

- FS-448E-POE

PoE pre-standard detection is a global setting for the following FortiSwitch models: FS-224D-POE, FS-124E-POE, FS-124E-FPOE, 148F-POE, and 148F-FPOE.

For the other FortiSwitch PoE models, PoE pre-standard detection is set on each port.

Before FortiSwitchOS 7.0.0, `poe-pre-standard-detect` was set to `enable` by default. Starting in FortiSwitchOS 7.0.0, `poe-pre-standard-detect` is set to `disable` by default.

<!-- page 156 -->

### Configuring perpetual PoE

Starting in FortiSwitchOS 7.2.1, some FortiSwitch PoE models provide perpetual PoE so that a FortiSwitch unit has uninterrupted power while restarting. By default, PoE power is not provided while a FortiSwitch unit restarts.

To see which models support this feature, refer to the FortiSwitch feature matrix.

To configure perpetual PoE:

```
config switch physical-port
   edit <PoE_port_name>
      set poe-port-power {normal | perpetual | perpetual-fast}
   next
end
```

| Variable | Description |
|---|---|
| normal | PoE power is not provided while a switch restarts. |
| perpetual | PoE power is provided during a soft reboot (switch is restarted while powered up). |
| perpetual-fast | PoE power is provided during a hard reboot (the switchʼs power is physically turned off and then on again). |

### Determining the PoE power capacity

Using the GUI:

Go to Switch > Physical Ports. The Power column displays the power capacity for each PoE port.

Using the CLI:

```
get switch poe inline
```

### Resetting the PoE power

Using the GUI:

1. Go to Switch > Physical Ports . 2. Select a port and then select POE Reset. 3. In the confirmation dialog box, select Reset.

Using the CLI:

```
execute poe-reset <port>
```

<!-- page 157 -->
### Displaying PoE information

Using the GUI:

Go to Switch > Physical Ports to see information about each PoE port. Hover over the traffic column to get specific values.

Using the CLI:

```
diagnose switch poe status <port_name>
```

The following example displays the information for port 6:

```
diagnose switch poe status port6
Port(6) Power:4.20W, Power-Status: Delivering Power
Power-Up Mode: Normal Mode
Remote Power Device Type: IEEE802.3AT PD
Power Class: 4
Defined Max Power: 30.0W, Priority:3
Voltage: 54.00V
Current: 71mA
```

### Energy-efficient Ethernet

When no data is being transferred through a port, energy-efficient Ethernet (EEE) puts the data link in sleep mode to reduce the power consumption of the FortiSwitch unit. When data flows through the port, the port resumes using the normal amount of power. EEE works over standard twisted-pair copper cables and supports 10 Mbps, 100 Mbps, 1 Gps, and 10 Ge. EEE does not reduce bandwidth or throughput.

If you are using the CLI, you can also specify the number of microseconds that circuits are turned off to save power and the number of microseconds during which no data is transmitted while the circuits that were turned off are being restarted.

In addition, you can use the LLDP 802.3 TLV to advertise the EEE configuration.

- EEE only works when the port speed is set to auto-negotiation.

- EEE is not supported on SFP and QSFP modules.

Using the GUI:

1. Go to Switch > Physical Ports. 2. Select a port and then select Edit. 3. Under Energy-Efficient Ethernet, select Enable. 4. To save your changes, select Update.

<!-- page 158 -->

To check which ports have EEE enabled, go to Switch > Physical Ports. A green arrow in the EEE column indicates that EEE is enabled for that port. A red arrow in the EEE column indicates that EEE is disabled for that port.

Using the CLI:

NOTE: When you change the `eee-tx-wake-time` value, the port resets, and the connection is lost briefly.

```
config switch physical-port
   edit <port_name>
      set energy-efficient-ethernet {enable | disable}
      set eee-tx-idle-time <0-2560>
      set eee-tx-wake-time <0-2560>
   end
```

For example, to use EEE on port 7:

```
config switch physical-port
   edit port7
      set energy-efficient-ethernet enable
      set eee-tx-idle-time 500
      set eee-tx-wake-time 200
   end
```

To check that EEE is enabled on port 7:

```
diagnose switch physical-ports eee-status port7
```

To check which ports have EEE enabled:

```
diagnose switch physical-ports eee-status
```

To advertise the EEE configuration in the LLDP 802.3 TLV:

```
config switch lldp profile
   edit <profile_name>
      set 802.3-tlvs eee-config
   next
end
```

To check that the EEE configuration is being advertised:

```
diagnose switch physical-ports eee-status
```

### Diagnostic monitoring interface module status

With the diagnostic monitoring interface (DMI), you can view the following information

- Module details (detail)

- Eeprom contents (eeprom)

- Module limits (limit)

- Module status (status)

- Summary information of all a port’s modules (summary)

<!-- page 159 -->

Using the GUI:

Go to Switch > Monitor > Modules.

Using the CLI:

Use the following commands to enable or disable DMI status for the port. If you set the status to `global`, the port setting will match the global setting:

```
config switch physical-port
   edit <interface>
      set dmi-status {disable | enable | global}
   end
```

Use the `get switch modules detail/status` command to display DMI information:

```
S148FNTF20000098 # get switch modules detail port50
____________________________________________________________
Port(port50)
identifier
                 SFP/SFP+
connector
                 Unk(0x00)
transceiver
                 1000-Base-T
encoding
                 8B/10B
Length Decode Common
       length_smf_1km
                       N/A
       length_cable
                       100 meter
SFP Specific
       length_smf_100m N/A
       length_50um_om2 N/A
       length_62um_om1 N/A
       length_50um_om3 N/A
vendor
                 FINISAR CORP.
vendor_oid
                 0x009065
vendor_pn
                 FCLF-8521-3
vendor_rev
vendor_sn
                 PU71L2H
manuf_date
                 08/15/2015
```

<!-- page 160 -->
The following is an example of the output for the `get switch modules status` command:

```
FS1E48T419000004 # get switch modules status port50
____________________________________________________________
Port(port50)
temperature
                 23.957031 C
voltage
                 3.293100 volts
alarm_flags[0]
                 0x0000
warning_flags[0] 0x0000
laser_bias[0]
                 0.761600 mAmps
tx_power[0]
                 -2.246809 dBm
rx_power[0]
                 -2.926854 dBm
alarm_flags[1]
                 0x0000
warning_flags[1] 0x0000
laser_bias[1]
                 0.755200 mAmps
tx_power[1]
                 -1.993517 dBm
rx_power[1]
                 -3.300326 dBm
alarm_flags[2]
                 0x0000
warning_flags[2] 0x0000
laser_bias[2]
                 0.761600 mAmps
tx_power[2]
                 -2.105603 dBm
rx_power[2]
                 -2.486439 dBm
alarm_flags[3]
                 0x0000
warning_flags[3] 0x0000
laser_bias[3]
                 0.748800 mAmps
tx_power[3]
                 -2.128939 dBm
rx_power[3]
                 -2.641617 dBm
options
                 0x000F ( TX_DISABLE TX_FAULT RX_LOSS TX_POWER_LEVEL1 )
options_status
                 0x0008 ( TX_POWER_LEVEL1 )
```

### Configuring split ports

To see which models support this feature, refer to the FortiSwitch feature matrix.

This section covers the following topics:

- Notes on page 160

- Configuring a split port on page 161

### Notes

Review the following notes before configuring split ports:

- Use the `set port-configuration ?` command to check which ports are supported for each model.

- Starting in FortiSwitchOS 7.6.0, FortiSwitchOS supports 128 ports in software plus the internal and mgmt interfaces (for a total of 130 ports), which allows for more ports to be split. Previously, the maximum number of ports supported in software was 64.

- Starting in FortiOS 6.2.0, splitting ports is supported in FortiLink mode (that is, the FortiSwitch unit managed by a FortiGate unit).

- Use `10000full` for the general 10G interface configuration. If that setting does not work, use `10000cr` for copper connections (with copper cables such as 10GBASE-CR) or use `10000sr` for fiber connections (fiber optic transceivers such as 10GBASE-SR/-LR/-ER/-ZR).

<!-- page 161 -->

### Configuring a split port

To configure a split port:

```
config switch phy-mode
   set port-configuration {default | 4x100G | 6x40G | 4x4x25G}
   set {<port-name>-phy-mode <single-port>} {4x25G | 4x10G | 4x1G | 2x50G}
   ...
    (one entry for each port that supports split port)
end
```

The following settings are available:

- `4x100G`—For 1048E, enable the maximum speed (100G) of ports 49 through 52.

- `6x40G`—For 1048E, enable the maximum speed (40G) of ports 49 through 54.

- `4x4x25G`—For 1048E, enable the maximum speed (100G) of ports 49 through 52; each split port has a maximum speed of 25G.

- `single-port`—Use the port at the full base speed without splitting it.

- `4x25G`—For 100G QSFP only, split one port into four subports of 25 Gbps each. NOTE: For the FS-T1024E, FS-T1024F-FPOE, and FS-1024E models, `detect-by-module` selects the correct speed for the subports. If you insert a 100G QSFP28 module, the subports are automatically changed to 4x25G. If you insert a 40G QSFP+ module, the subports are automatically changed to 4x10G.

- `4x10G`—For 40G or 100G QSFP only, split one port into four subports of 10Gbps each.

- `4x1G`—For 40G or 100G QSFP only, split one port into four subports of 1 Gbps each.

- `2x50G`—For 100G QSFP only, split one port into two subports of 50 Gbps each.

In the following example, a FortiSwitch 3032E model is configured with ports 10, 14, and 28 set to 4x10G:

```
config switch phy-mode
   set port5-phy-mode 1x40G
   set port6-phy-mode 1x40G
   set port7-phy-mode 1x40G
   set port8-phy-mode 1x40G
   set port9-phy-mode 1x40G
   set port10-phy-mode 4x10G
   set port11-phy-mode 1x40G
   set port12-phy-mode 1x40G
   set port13-phy-mode 1x40G
   set port14-phy-mode 4x10G
   set port15-phy-mode 1x40G
   set port16-phy-mode 1x40G
   set port17-phy-mode 1x40G
   set port18-phy-mode 1x40G
   set port19-phy-mode 1x40G
   set port20-phy-mode 1x40G
   set port21-phy-mode 1x40G
   set port22-phy-mode 1x40G
   set port23-phy-mode 1x40G
   set port24-phy-mode 1x40G
   set port25-phy-mode 1x40G
   set port26-phy-mode 1x40G
   set port27-phy-mode 1x40G
   set port28-phy-mode 4x10G
end
```

<!-- page 162 -->
In the following example, a FortiSwitch 1048E model is configured so that each port is split into four subports of 25 Gbps each.

```
config switch phy-mode
   set port-configuration 4x4x25G
   set port49-phy-mode 4x25G
   set port50-phy-mode 4x25G
   set port51-phy-mode 4x25G
   set port52-phy-mode 4x25G
end
```

In the following example, the FS-T1024E or FS-T1024F-FPOE or FS-1024E model is configured so that each port is split into four subports. Use `detect-by-module` to select the correct speed. If you insert a 100G QSFP28 module, the subports are automatically changed to 4x25G. If you insert a 40G QSFP+ module, the subports are automatically changed to 4x10G.

```
config switch phy-mode
   set port25-phy-mode 4x25G
   set port26-phy-mode 4x25G
end
config switch physical-port
   edit "port25.3"
      set lldp-profile "default-auto-isl"
      set speed detect-by-module
   next
end
```

To configure one of the split ports, use the notation ".x" to specify the split port:

```
config switch physical-port
   edit "port1"
      set lldp-profile "default-auto-isl"
      set speed 40000full
   next
   edit "port2"
      set lldp-profile "default-auto-isl"
      set speed 40000full
   next
   edit "port3"
      set lldp-profile "default-auto-isl"
      set speed 40000full
   next
   edit "port4"
      set lldp-profile "default-auto-isl"
      set speed 40000full
   next
   edit "port5.1"
      set speed 10000full
   next
   edit "port5.2"
      set speed 10000full
   next
   edit "port5.3"
      set speed 10000full
   next
   edit "port5.4"
      set speed 10000full
   next
end
```

<!-- page 163 -->
### Configuring QSFP low-power mode

On FortiSwitch models with QSFP (quad small form-factor pluggable) ports, you can enable or disable the low-power mode with the following CLI commands:

```
config switch physical-port
   edit <port_name>
      set qsfp-low-power-mode {enabled | disabled}
   end
```

For example:

```
config switch physical-port
   edit port12
      set qsfp-low-power-mode disabled
   end
```

### Configuring physical port loopbacks

You can use the CLI to loop a physical port back on itself, either locally or remotely:

- The local loopback is a physical-layer loopback. If the hardware does not support a physical-layer loopback, a MAC-address loopback is used instead.

- The remote loopback is a physical-layer lineside loopback.

By default this feature is disabled.

To configure a physical port loopback:

```
config switch physical-port
   edit <port_name>
      set loopback {disable | local | remote}
   next
end
```

### Configuring forward error correction

Refer to the FortiSwitch feature matrix for details about which FortiSwitch model supports this feature.

You can use the CLI to set the forward error correction (FEC) state of a port.

```
config switch physical-port
   edit <port_name>
      set fec-state {cl108 | cl74 | cl91 | detect-by-module | disabled}
   end
```

<!-- page 164 -->
| Variable | Description |
|---|---|
| cl108 | Enable Clause 108 RS-FEC, which only applies to 25-Gbps ports on the FS- 3032G model. |
| cl74 | Enable Clause 74 FEC, which only applies to 25-Gbps ports. |
| cl91 | Enable Clause 91 RS-FEC, which applies to 25-Gbps and 100-Gbps ports. |
| detect-by-module | Starting in FortiSwitchOS 7.0.0, the 25-Gbps and 100-Gbps ports automatically detect whether FEC is supported by the module. Starting in FortiSwitchOS 7.0.1, the 25-Gbps and 100-Gbps split ports automatically detect whether FEC is supported by the module. This value is the default. |
| disabled | Disable FEC. |

You can set the FEC state on the 25G ports of the FS-1048E and FS-3032E models with the following commands:

```
config switch physical-port
   edit <split_port_name>
      set fec-state {cl74 | detect-by-module | disabled}
   end
```

You can set the FEC state on the 25G ports of the FS-3032G model with the following commands:

```
config switch physical-port
   edit <split_port_name>
      set fec-state {cl108 | cl74 | cl91 | detect-by-module | disabled}
   end
```

You can set the FEC state on the 100G ports of the FS-1048E, FS-3032E, FS-3032G, and FS-2048F models with the following commands:

```
config switch physical-port
   edit <split_port_name>
      set fec-state {cl91 | detect-by-module | disabled}
   end
```

Use the `diagnose switch physical-ports list <port_name>` command to verify the current FEC state.

Starting in FortiSwitchOS 6.4.0, `cl74` is enabled as the default setting for 25G ports, and `cl91` is enabled as the default setting for 100G ports.

Starting in FortiSwitchOS 7.0.0, by default, the 25G and 100G ports of the FS-1048E and FS-3032E models now automatically detect whether FEC is supported by the module.

Starting in FortiSwitchOS 7.0.1, you can use the `set fec-state detect-by-module` command to allow split ports of the FS-1048E and FS-3032E models to automatically detect whether FEC is supported by the module.

## Switched interfaces

Default configuration will suffice for regular switch ports. By default, VLAN is set to 1, STP is enabled, and all other optional capabilities are disabled.

<!-- page 165 -->

You can configure optional capabilities such as STP, sFlow , Port security, and Private VLANs. These capabilities are covered in subsequent sections of this document.

Using the GUI:

1. Go to Switch > Interfaces. 2. Select one or more interfaces to update and select Edit. If you selected more than one port, the port names are displayed in the name field, separated by commas. 3. Enter new values as required for the Native VLAN and Allowed VLANs fields. 4. Select OK to save your changes.

Using the CLI:

```
config switch interface
   edit <port>
      set native-vlan <vlan>
      set allowed-vlans <vlan> [<vlan>] [<vlan> - <vlan>]
      set untagged-vlans <vlan> [<vlan>] [<vlan> - <vlan>]
      set stp-state {enabled | disabled}
      set edge-port {enabled | disabled}
```

### Viewing interface configuration

Using the GUI:

Go to Switch > Interfaces.

Using the CLI:

```
show switch interface <port>
```

Display port settings using following command:

```
config switch interface
   edit <port>
      get
```

## Dynamic MAC address learning

You can enable or disable dynamic MAC address learning on a port. The existing dynamic MAC entries are deleted when you change this setting. If you disable MAC address learning, you can set the behavior for an incoming packet with an unknown MAC address (to drop or forward the packet).

You can limit the number of learned MAC addresses on an interface or VLAN. The limit ranges from 1 to 128. If the learning limit is set to zero (the default), no limit exists. When the limit is exceeded, the FortiSwitch unit adds a warning to the system log.

<!-- page 166 -->

### Configuring dynamic MAC address learning

Use the following CLI commands to configure dynamic MAC address learning:

```
config switch physical-port
   edit <port>
      set l2-learning (enable | disable)
      set l2-sa-unknown (drop | forward)
   end
config switch interface
   edit <port>
      set learning-limit <0-128>
   end
config switch vlan
   edit <VLAN_ID>
      set learning {enable | disable}
      set learning-limit <0-128>
   end
```

If you enable 802.1X MAC-based authorization on a port, you cannot change the `l2-learning` setting.

### Changing when MAC addresses are deleted

By default, each learned MAC address is deleted after 300 seconds. The value ranges from 10 to 1,000,000 seconds. Set the value to zero to not delete learned MAC addresses.

Use the following command to change this value:

```
config switch global
   set mac-aging-interval 200
end
```

### Logging dynamic MAC address events

By default, dynamic MAC address events are not logged. When you enable logging for an interface, the following events are logged:

- When a dynamic MAC address is learned

- When a dynamic MAC address is moved

- When a dynamic MAC address is deleted

If too many events happen within a short period of time, some events might not be logged.

To enable the logging of dynamic MAC address events:

```
config switch interface
   edit <interface_name>
      set log-mac-event enable
   end
```

<!-- page 167 -->
To view the log entries:

```
execute log display
```

### Using the learning-limit violation log

If you want to see the first MAC address that exceeded a learning limit for an interface or VLAN, you can enable the learning-limit violation log for a FortiSwitch unit. Only one violation is recorded per interface or VLAN.

By default, the learning-limit violation log is disabled. The most recent violation that occurred on each interface or VLAN is logged. After that, no more violations are logged until the log is reset for the triggered interface or VLAN. Only the most recent 128 violations are displayed in the console.

Using the GUI:

1. Go to Switch > MAC Limit. 2. Enable or disable Enable Learning Limit Violation recording globally.

Using the CLI:

```
config switch global
   set log-mac-limit-violations {enable | disable}
end
```

The `set log-mac-limit-violations` command is only displayed if your FortiSwitch model supports it.

To view the content of the learning-limit violation log, use one of the following commands:

- `get switch mac-limit-violations all`—to see the first MAC address that exceeded the learning limit on any interface or VLAN. An asterisk by the interface name indicates that the interface-based learning limit was exceeded. An asterisk by the VLAN identifier indicates the VLAN-based learning limit was exceeded.

- `get switch mac-limit-violations interface <interface_name>`—to see the first MAC address that exceeded the learning limit on a specific interface.

- `get switch mac-limit-violations vlan <VLAN_ID>`—to see the first MAC address that exceeded the learning limit on a specific VLAN. This command is only displayed if your FortiSwitch model supports it.

To reset the learning-limit violation log, use one of the following commands:

- `execute mac-limit-violation reset all`—Use this command to clear all learning-limit violation logs or to clear the shutdown state of a port caused by the `set learning-limit-action shutdown` command.

- `execute mac-limit-violation reset interface <interface_name>`—Use this command to clear the learning-limit violation log for a specific interface or to clear the shutdown state of a port caused by the `set` `learning-limit-action shutdown` command.

- `execute mac-limit-violation reset vlan <VLAN_ID>`—Use this command to clear the learning-limit violation log for a specific VLAN.

<!-- page 168 -->

You can also specify how often the learning-limit violation log is reset. When the mac-violation-timer expires, it will also clear the shutdown state of a port caused by the `set learning-limit-action shutdown` command.

To specify how often the learning-limit violation log is rest:

```
config switch global
   set log-mac-limit-violations enable
   set mac-violation-timer <0-1500>
end
```

For example:

```
config switch global
   set log-mac-limit-violations enable
   set mac-violation-timer 60
end
```

### Configuring learning-limit violation actions

Starting in FortiSwitchOS 7.0.2, when the MAC learning limit is exceeded, you can specify that the interface that it is configured on is disabled (`set learning-limit action shutdown`) or that no action is taken (`set learning-limit` `action none`). The `learning-limit-action` applies only to physical switch port interfaces, not to trunks or VLANs.

To configure the action for learning-limit violations:

```
config switch global
   set log-mac-limit-violations enable
end
config switch interface
   edit <port_name>
      set learning-limit <1-128>
      set learning-limit-action {none | shutdown}
   next
end
```

After shutting down the port with the `set learning-limit-action shutdown` command, you can bring it back up in two ways:

- With the `execute mac-limit-violation reset {interface <port_name> | all}` command.

- With the `set mac-violation-timer <integer>` command (under `config switch global`).

Starting in FortiSwitchOS 7.0.2, you can configure an SNMP trap so that you receive a message when the MAC learning limit is exceeded.

To configure the SNMP trap for learning-limit violations:

```
config switch global
   set log-mac-limit-violations enable
end
config system snmp community
   edit <index_number>
      set events llv
   next
end
```

<!-- page 169 -->
## Layer-2 table

FortiSwitchOS uses the layer-2 table to store static MAC addresses and dynamic MAC addresses. Starting in FortiSwitchOS 7.0.0, you can use the CLI to control whether the size of the layer-2 table is checked and how often. By default, this feature is disabled. When you enable this feature, two checks are performed for each platform:

- The first time that the layer-2 table size is more than 75-percent full for each platform, FortiSwitchOS adds a warning to the system log.

- The first time that the layer-2 table size is less than 70-percent full for each platform, FortiSwitchOS adds a warning to the system log.

When you enable this feature, FortiSwitchOS checks the layer-2 table every 2 minutes. You can change how often the layer-2 table is checked to 5-86,400 seconds.

To enable this feature and specify the interval:

```
config switch global
   set l2-memory-check enable
   set l2-memory-check-interval <number_of_seconds>
end
```

For example:

```
config switch global
   set l2-memory-check enable
   set l2-memory-check-interval 1000
end
```

To disable this feature:

```
config switch global
   set l2-memory-check disable
end
```

## TFTP network port

When you power on the FortiSwitch unit, the BIOS performs basic device initialization. When this activity is complete, and before the OS starts to boot, you can click any key to bring up the boot menu.

From the menu, click the "I" key to configure TFTP settings. With newer versions of the BIOS, you can specify the network port (where you have connected your network cable). If you are not prompted to specify the network port, you must connect your network cable to the default network port:

- If the switch model has a WAN port, the WAN port is the network port.

- If the switch has no WAN port, the highest port number is the network port.

<!-- page 170 -->

## Cable diagnostics

To see which models support this feature, refer to the FortiSwitch feature matrix.

NOTE: There are some limitations for cable diagnostics on the FS-124E, FS-124E-POE, FS-124E-FPOE, FS-148E, and FS-148E-POE models:

- Crosstalk cannot be detected.

- There is a 5-second delay before results are displayed.

- The value for the cable length is inaccurate.

- The results are inaccurate for open and short cables.

You can check the state of cables connected to a specific port. The following pair states are supported:

- Open

- Short

- Ok

- Open_Short

- Unknown

- Crosstalk

If no cable is connected to the specific port, the state is Open, and the cable length is 0 meters.

Using the GUI:

1. Go to Switch > Physical Ports. 2. Select Cable Diagnostic for the appropriate port. 3. Select Continue to start the cable diagnostics. NOTE: Running cable diagnostics on a port that has the link up will interrupt the traffic for several seconds. 4. Select Back to Physical Ports to close the Cable Diagnostics window.

Using the CLI:

Use the following command to run a time domain reflectometry (TDR) diagnostic test on cables connected to a specific port:

```
diagnose switch physical-ports cable-diag <physical port name>
```

NOTE: Running cable diagnostics on a port that has the link up will interrupt the traffic for several seconds.

For example:

```
# diagnose switch physical-ports cable-diag port1
port1: cable (4 pairs, length +/- 10 meters)
pair A Open, length 0 meters
pair B Open, length 0 meters
pair C Open, length 0 meters
pair D Open, length 0 meters
```

<!-- page 171 -->
Use the following command to check the medium dependent interface crossover (MDI-X) interface status for a specific port:

```
diagnose switch physical-ports mdix-status <physical port name>
```

For example:

```
# diagnose switch physical-ports mdix-status port1
port1: MDIX(Crossover)
```

## Link aggregation groups

This section provides information on how to configure a link aggregation group (LAG). For LAG control, the FortiSwitch unit supports the industry-standard Link Aggregation Control Protocol (LACP). The FortiSwitch unit supports LACP in active and passive modes. In active mode, you can optionally specify the minimum and maximum number of active members in a trunk group.

If the trunk is in LACP mode and has ports with different speeds, the ports of the same negotiated speed are grouped in an aggregator.

If multiple aggregators exist, one and only one of the aggregators is used by the trunk.

You can use the CLI to specify how the aggregator is selected:

- When the `aggregator-mode` is set to `bandwidth`, the aggregator with the largest bandwidth is selected. This mode is the default.

- When the `aggregator-mode` is set to `count`, the aggregator with the largest number of ports is selected.

The FortiSwitch unit supports flap-guard protection for switch ports in a LAG.

Starting in FortiSwitchOS 7.4.0, LACP fallback mode is supported in the CLI. LACP fallback mode allows a selected port to stay up so that a device not running LACP can still connect to the network. LACP fallback mode is useful if you have a preboot execution environment (PXE) and need to download an image from the network before running LACP.

When you select the fallback port for a switch trunk, the aggregate interface will use the LACP fallback mode if the trunk does not receive any LACP protocol data units (PDUs). The fallback port is set to up, and all other ports are blocked. When the trunk starts receiving LACP PDUs again, the switch trunk changes from fallback mode to LACP.

When the switch trunk is running LACP and stops receiving LACP PDUs:

- There is a 90-second delay before LACP fallback mode if the `lacp-speed` for the switch trunk is set to `slow`.

- There is a 30-second delay before LACP fallback mode if the `lacp-speed` for the switch trunk is set to `fast`.

The following are the requirements and limitations for LACP fallback mode:

- If you are using MCLAG, do not configure fallback mode on more than one MCLAG switch. If you configure fallback mode on both MCLAG switches, the `diagnose switch mclag peer-consistency-check` command will report it as a mismatch.

- You cannot use fallback mode with the `min_bundle` or `max_bundle` setting.

- You cannot use fallback mode with an MCLAG split-brain state.

<!-- page 172 -->

### Configuring the trunk and LAG ports

It is important to configure the trunk to prevent loops.

Using the GUI:

1. Go to Switch > Trunks and select Add Trunk. 2. Give the trunk an appropriate name. 3. For the mode, select Static, LACP Active, LACP Passive, or Fortinet Trunk. 4. Add the required ports to the Included list. 5. Select Create.

Using the CLI:

```
config switch trunk
   edit <trunk name>
      set aggregator-mode {bandwidth | count}
      set description <description_string>
      set members <ports>
      set mode {lacp-active | lacp-passive | static}
      set member-withdrawal-behavior {block | forward}
      set lacp-speed {fast | slow}
      set bundle [enable|disable]
         set min_bundle <integer>
         set max_bundle <integer>
      set port-selection-criteria
           {src-ip | src-mac | dst-ip |dst-mac | src-dst-ip |src-dst-mac}
   end
end
```

The `set auto-isl` command (under `config switch trunk`) is used when a trunk is automatically managed by the system. Do not set this command on trunks that you want to manage, for example, when the FortiSwitch unit is in standalone mode without auto-topology (`config switch auto-network`) enabled.

<!-- page 173 -->

### Example configuration

The following is an example CLI configurations for trunk/LAG ports:

Trunk/LAG ports

To configure Trunk 2 on FortiSwitch 1:

1. Configure the trunk 2 interface and assign member ports as a LAG group:

```
config switch trunk
   edit trunk2
      set members "port4" "port5"
      set description test
      set mode lacp-passive
      set port-selection criteria src-dst-ip
   end
end
```

2. Configure the trunks to allow the VLANs:

```
config switch interface
   edit trunk2
      set allowed-vlans 2,8
   next
end
```

To configure Trunk 2 on FortiSwitch 2:

1. Configure the trunk 2 interface and assign member ports as a LAG group:

```
config switch trunk
   edit trunk2
      set members "port8" "port10"
      set description test
      set mode lacp-active
      set port-selection criteria src-dst-ip
   end
end
```

2. Configure the trunks to allow the VLANs:

```
config switch interface
   edit trunk2
      set allowed-vlans 2,8
   next
end
```

<!-- page 174 -->
### Configuring LACP fallback mode

To configure LACP fallback mode:

```
config switch trunk
   edit <trunk_name>
      set mode {lacp-active | lacp-passive}
      set fallback-port <port_name>
   next
end
```

For example:

```
config switch trunk
   edit LACPtrunk
      set mode lacp-active
      set fallback-port port5
   next
end
```

### Checking the trunk configuration

Using the GUI:

Go to Switch > Trunks or Switch > Monitor > Trunks.

Using the CLI:

```
diagnose switch trunk list
```

## MCLAG

A link aggregation group (LAG) provides link-level redundancy. A multichassis LAG (MCLAG) provides node-level redundancy by grouping two FortiSwitch models together so that they appear as a single switch on the network. If either switch fails, the MCLAG continues to function without any interruption, increasing network resiliency and eliminating the delays associated with the Spanning Tree Protocol (STP).

This section covers the following topics:

- Notes on page 175

- Example configuration on page 176

- Detecting a split-brain state on page 177

- Viewing the configured trunk on page 179

- Configuring an MCLAG with IGMP snooping on page 179

- Configuring an MCLAG with MLD snooping on page 180

<!-- page 175 -->

### Notes

For static routes in standalone, MCLAG, or layer-3 MCLAG network topologies, Fortinet recommends using a link monitor or BFD to detect whether the gateway is available.

- When you form an MCLAG from two switches, the trunk name must be the same in each switch configuration.

- When min_bundle or max_bundle is combined with MCLAG, the bundle limit properties are applied only to the local aggregate interface.

- Fortinet recommends that both peer switches be of the same hardware model and same software version. Mismatched configurations might work but are unsupported.

- There is a maximum of two FortiSwitch units per MCLAG peer group.

- Starting in FortiSwitchOS 3.6.4, by default, the MCLAG can use the STP.

- To use static MAC addresses within a MCLAG, you need to configure MAC addresses on both switches that form the LAG.

- When you run an MCLAG, Fortinet recommends but does not require that peers use the same hardware and software versions. Some hosts might not be dual-homed supported when MCLAG peers have different hardware; administrators need to size the layer-2 network to the MCLAG peer with the lowest capacity.

- From the STP treeʼs point of view, the MCLAG switches should not present themselves differently as a single MCLAG dual-homed virtual switch (accessed through an MCLAG trunk) and as a pair of STP running switches (accessed through asymmetric individual ports, typically in a ring topology). For example, the spanning tree with its root bridge outside of the MCLAG switches cannot connect to it through a dual-homed trunk on one side, while connecting to the MCLAG switches with asymmetric ports at the same time. Such configurations present a mixed view of the MCLAG switches to the STP instance and are not supported.

- If you enable an ICL on the port on one end and not the other, an STP loop occurs. To prevent this problem, enable the ICL on the ports on both ends. Fortinet recommends shutting down the port before enabling the ICL.

<!-- page 176 -->

### Example configuration

The following is an example CLI configurations for a MCLAG:

1. Shut down the ports for the LAG on Switch1 before enabling the ICL:

```
config switch physical-port
   edit port15
      set status down
   next
   edit port16
      set status down
   next
end
```

2. Create a LAG by configuring the ports for Switch1:

```
config switch trunk
   edit "MCLAG-ICL-trunk"
      set mode lacp-active
      set mclag-icl enable
      set members "port15" "port16"
   next
end
```

3. Bring up the ports for the LAG on Switch1 after enabling the ICL:

```
config switch physical-port
   edit port15
      set status up
   next
   edit port16
      set status up
   next
end
```

4. Set up the MCLAG for Switch1:

```
config switch trunk
   edit "first-mclag"
      set mode lacp-active
      set mclag enable
      set members "port7" "port8"
   next
end
```

<!-- page 177 -->
5. Shut down the ports for the LAG on Switch2 before enabling the ICL:

```
config switch physical-port
   edit port6
      set status down
   next
   edit port7
      set status down
   next
end
```

6. Create a LAG by configuring the ports for Switch2:

```
config switch trunk
   edit "MCLAG-ICL-trunk"
      set mode lacp-active
      set mclag-icl enable
      set members "port6" "port7"
   next
end
```

7. Bring up the ports for the LAG on Switch2 after enabling the ICL:

```
config switch physical-port
   edit port6
      set status up
   next
   edit port7
      set status up
   next
end
```

8. Set up the MCLAG for Switch2:

```
config switch trunk
   edit "first-mclag"
      set mode lacp-active
      set mclag enable
      set members "port9" "port10"
   next
end
```

9. Set up the dual-homed trunk for Switch3:

```
config switch trunk
   edit "dht"
      set mode lacp-active
      set members "port1" "port2" "port3" "port4"
   next
 end
```

### Detecting a split-brain state

A split-brain state occurs when communication between the MCLAG peers over the interchassis link (ICL) trunk is lost while both switches are still processing traffic, which could cause network issues. Enabling split-brain detection prevents this condition by making one MCLAG peer go dormant, while the other remains active and forwarding traffic. When

<!-- page 178 -->

communication over the ICL trunk is re-established, the dormant MCLAG peer becomes active again. Enabling split-brain detection does not prevent either MCLAG peer from going down. By default, split-brain detection is disabled.

Starting in FortiSwitchOS 6.2.2, you can use the CLI to detect when an MCLAG is in a split-brain state when the MCLAG ICL trunk is down. When the LACP is up again, the MCLAG trunk is reestablished. You can use this command in both one-tier and two-tier MCLAG topologies.

Starting in FortiSwitchOS 7.0.1, you can use the `set mclag-split-brain-priority` command to specify which switch goes dormant when the split-brain state occurs by setting the priority of each switch. The priority can be 0-100 and is 50 by default. The switch peer with the lowest priority value goes dormant when the split-brain state occurs. If both switch peers have the same priority, the switch with the lowest numerical MAC address goes dormant when the split-brain state occurs.

Starting in FortiSwitchOS 7.0.1, you can enable the `set mclag-split-brain-all-ports-down` command to force the switch going dormant to shut down all ports before going dormant. The state of the ICL trunk ports is not changed. By default, this option is disabled.

Starting in FortiSwitchOS 7.6.2, the MCLAG topology can support a dual-homed connection with third-party switches; such a topology must have at least one FortiSwitch unit with a dual-homed connection to help decide whether one MCLAG peer switch should go all-ports-down after a split-brain state occurs.

When there are third-party switches in the MCLAG topology, the `set mclag-split-brain-priority` command is not supported.

Starting in FortiSwitchOS 7.4.1, FortiSwitchOS can distinguish between the ICL being down and a peer switch being down or getting restarted. When a peer switch is down or restarted, the other switch does not mistakenly detect a split-brain state and shut down all ports. This feature requires at least one dual-homed FortiSwitch unit connected to the MCLAG peer group. For example:

<!-- page 179 -->

To detect a split-brain state:

1. Configure the detection of the split-brain state for Switch1:

```
config switch global
   set mclag-split-brain-detect enable
   set mclag-split-brain-all-ports-down {enable | disable}
   set mclag-split-brain-priority <0-100>
   set mclag-peer-info-timeout <30-600>
end
```

2. Configure the detection of the split-brain state for Switch2:

```
config switch global
   set mclag-split-brain-detect enable
   set mclag-split-brain-all-ports-down {enable | disable}
   set mclag-split-brain-priority <0-100>
   set mclag-peer-info-timeout <30-600>
end
```

3. Set up the dual-homed trunk for Switch3. NOTE: You must include the `set mclag enable` command on the dual-homed trunk.

```
config switch trunk
   edit "dht"
      set mode lacp-active
      set mclag enable
      set members "port1" "port2" "port3" "port4"
   next
end
```

NOTE:

- You must configure `set mclag-split-brain-detect enable` on both MCLAG peer switches.

- Enabling split-brain detection can cause some traffic loss while the LACP is renegotiated.

- You can configure split-brain detection for multiple MCLAG pairs, but only one split-brain failure in a system is supported. You must fix the split-brain failure before proceeding.

### Viewing the configured trunk

Using the GUI:

Go to Switch > Monitor > Trunks.

Using the CLI:

```
diagnose switch mclag icl
diagnose switch mclag list
```

### Configuring an MCLAG with IGMP snooping

For IGMP snooping to work correctly in an MCLAG, you need to enable the `set mclag-igmpsnooping-aware` command on all FortiSwitch units in the network topology and enable the `set igmp-snooping-flood-reports` and `set mcast-snooping-flood-traffic` commands on each MCLAG core FortiSwitch unit. For example:

```
config switch global
   set mac-aging-interval 600
   set mclag-igmpsnooping-aware enable
   config port-security
      set max-reauth-attempt 3
   end
end
config switch interface
   edit "D483Z15000094-0"
      set native-vlan 4094
      set allowed-vlans 1-4094
      set dhcp-snooping trusted
      set stp-state disabled
      set edge-port disabled
      set igmp-snooping-flood-reports enable
      set mcast-snooping-flood-traffic enable
      set snmp-index 58
   next
end
```

<!-- page 180 -->
### Configuring an MCLAG with MLD snooping

For MLD snooping to work correctly in an MCLAG, you need to enable the `set mld-snooping-flood-reports` and `set mcast-snooping-flood-traffic` commands on each MCLAG core FortiSwitch unit.

## Multi-stage load balance

You can use a FortiSwitch unit to configure multi-stage load balancing on a set of FortiGate units. This capability allows you to scale security processing while maintaining a simple basic architecture. This configuration is commonly referred to a “firewall sandwich.”

Because the FortiGate unit provides session-aware analysis, the load distribution algorithm must be symmetric (traffic for a given session, in both directions, must all traverse the same FortiGate unit).

For larger scale deployment, the topology uses multiple layers of load distribution to allow for far larger numbers of FortiGate devices.

<!-- page 181 -->

The hash at the first and second stages must be symmetric. The two stages must provide different hashing results.

### Configuring the trunk ports

Use the following commands to configure the trunk members and set the port-selection criteria:

```
config switch trunk
   edit <trunk name>
      set description <description_string>
      set members <ports>
      set mode {fortinet-trunk | lacp-active | lacp-passive | static}
      set port-selection-criteria src-dst-ip-xor16
   end
end
```

### Heartbeats

When in Fortinet-trunk mode, Heartbeat capability is enabled. Heartbeat messages monitor the status of FortiGate units. If one is unavailable, the FortiSwitch unit stops sending traffic to that FortiGate unit until the FortiGate unit becomes available.

If you enable `hb-verify`, each received heartbeat frame will be validated to match the signature (transmit-port plus switch serial number) and the following configured heartbeat parameters:

- hb-in-vlan

- hb-src-ip

- hb-dst-ip

<!-- page 182 -->

- hb-src-upd-port

- hb-dst-udp-port

The destination MAC address of the heartbeat frame is set by default to 02:80:c2:00:00:02. You can change the value to any MAC address that is not a broadcast or multicast MAC address.

### Configuring heartbeats

Configure the heartbeat fields using trunk configuration commands, as shown in this section. By default, all of the configurable values are set to zero, and hb-verify is disabled.

Set the mode to `forti-hb` and set the heartbeat loss limit to a value between 3 and 32.

The heartbeat will transmit at 1-second intervals on any link in the trunk that is up. This value is not configurable.

The heartbeat frame has configurable parameters for the layer-3 source and destination addresses and the layer-4 UDP ports. You must also specify the transmit and receive VLANs.

```
config switch trunk
   edit hb-trunk
      set mode fortinet-trunk
      set members <port> [<port>] ... [<port>]
      set hb-loss-limit <3-32>
      set hb-out-vlan <int>
      set hb-in-vlan <int>
      set hb-src-ip <x.x.x.x>
      set hb-dst-ip <x.x.x.x>
      set hb-src-udp-port <int>
      set hb-dst-udp-port <int>
      set hb-verify [ enable | disable ]
end
```

To configure the destination MAC address:

```
config switch global
   set forti-trunk-dmac <mac address>
end
```

### Example

The following example creates trunk tr1 with heartbeat capability:

```
config switch trunk
   edit "tr1"
      set mode fortinet-trunk
      set members "port1" "port2"
      set hb-out-vlan 300
      set hb-in-vlan 500
      set hb-src-ip 10.105.7.200
      set hb-dst-ip 10.105.7.199
      set hb-src-udp-port 12345
      set hb-dst-udp-port 54321
      set hb-verify enable
   next
end
```

<!-- page 183 -->
## Unicast hashing

You can configure the trunk hashing algorithm for unicast packets to use the source port:

```
config switch global
   set trunk-hash-unicast-src-port {enable | disable}
end
```

### Loop guard

This feature is different from STP loop protection.

A loop in a layer-2 network results in broadcast storms that have far-reaching and unwanted effects. Loop guard helps to prevent loops. When loop guard is enabled on a switch port, the port monitors its subtending network for any downstream loops.

The loop guard feature is designed to work in concert with STP rather than as a replacement for STP. Each port that has loop guard enabled will periodically broadcast loop guard data packets (LGDP) packets to its network. If a broadcast packet is subsequently received by the sending port, a loop exists downstream.

You can also have the port check for a high rate of MAC address moves per second, which indicates a physical loop only when the rate exceeds the threshold for 6 consecutive seconds.

NOTE: If a port detects a loop, the system takes the port out of service to protect the overall network. The port returns to service after a configured timeout duration. If the timeout value is zero, you must manually reset the port.

By default, loop guard is disabled on all ports. When loop guard is enabled, the default `loop-guard-timeout` is 45 minutes, and the default `loop-guard-mac-move-threshold` is 0, which means that the traditional loop guard is used instead of the MAC-move loop guard.

### Configuring loop guard

Using the GUI:

1. Go to Switch > Interfaces. 2. Select one or more interfaces to update and then select Edit. If you selected more than one port, the port names are displayed in the name field, separated by commas. 3. Under Loop Guard, select Enable. 4. Select OK to save your changes.

Using the CLI:

```
config switch interface
   edit port <number>
      set loop-guard <enabled | disabled>
      set loop-guard-timeout <0-120 minutes>
      set loop-guard-mac-move-threshold <0-100 MAC address moves per second>
```

<!-- page 184 -->
When loop guard takes a port out of service, the system creates the following log messages:

```
Loop Guard: loop detected on <port_name>. Shutting down <port_name>
```

Use the following command to reset a port that detected a loop:

```
execute loop-guard reset <port>
```

### Viewing the loop guard configuration

Using the GUI:

Go to Switch > Monitor > Loop Guard.

Using the CLI:

```
diagnose loop-guard status
```

## LLDP-MED

The Fortinet data center switches support the Link Layer Discovery Protocol (LLDP) for transmission and reception wherein the switch will multicast LLDP packets to advertise its identity and capabilities. A switch receives the equivalent information from adjacent layer-2 peers.

Fortinet data center switches support LLDP-MED (Media Endpoint Discovery), which is an enhancement of LLDP that provides the following facilities:

- Auto-discovery of LAN policies (such as VLAN, layer-2 priority, and differentiated services settings), to enable plug-and-play networking.

- Device location discovery to allow the creation of location databases and Enhanced 911 services for Voice over Internet Protocol (VoIP).

- Extended and automated power management for power over Ethernet (PoE) endpoints.

- Inventory management, allowing network administrators to track their network devices, and determine their characteristics (manufacturer, software and hardware versions, serial or asset number).

The switch will multicast LLDP packets to advertise its identity and capabilities. The switch receives the equivalent information from adjacent layer-2 peers.

Starting in FortiSwitch 6.2.0, you can use the CLI to configure the location table used by LLDP-MED for enhanced 911 emergency calls.

This section covers the following topics:

- Configuration notes on page 305

- LLDP global settings on page 306

- Configuring LLDP profiles on page 310

- Configuring an LLDP profile for the port on page 316

- Enabling LLDP on a port on page 317

- Checking the LLDP configuration on page 317

- Configuration deployment example on page 318

<!-- page 185 -->

- Checking LLDP details on page 320

- LLDP OIDs on page 320

### Configuration notes

Review the following notes before configuring LLDP-MED:

- When 802.1X and LLDP turn on at the same port, switching between LLDP profiles requires a manual reset of all authentication sessions.

- Fortinet recommends LLDP-MED-capable phones.

- The FortiSwitch unit functions as a Network Connectivity device (that is, NIC, switch, router, and gateway), and will only support sending TLVs intended for Network Connectivity devices.

- LLDP supports up to 16 neighbors per physical port.

- The FortiSwitch unit accepts and parses packets using the CDP (Cisco Discovery Protocol) and count CDP neighbors towards the neighbor limit on a physical port. If neighbors exist, the FortiSwitch unit transmits CDP packets in addition to LLDP.

- With release 3.5.1, CDP is independently controllable through the `set cdp-status` command on the physical port. The FortiSwitch unit no longer requires a neighbor to trigger it to transmit CDP; it will transmit provided cdp-status is configured as tx-only or tx-rx. The default configuration for CDP-status is disabled. It still uses values pulled from the lldp-profile to configure its contents.

- LLDP must be globally enabled under the `config switch lldp settings` command for CDP to be transmitted or received:

- If a port is added into a virtual-wire (connects two ends of a controlled system using a radio frequency [RF] medium), the FortiSwitch unit will disable the transmission and receipt of LLDP and CDP packets and remove all neighbors from the port. This virtual-wire state is noted in the `get switch lldp neighbor-summary` command output.

- If the combination of configured TLVs exceeds the maximum frame size on a port, that frame cannot be sent.

- If a port is configured with an LLDP profile that has `auto-isl` enabled, the LLDP transmit frequency (normally set under `config switch lldp settings` with the `set tx-interval` command) for that port is overridden by the profileʼs `auto-isl-hello-timer` setting (the default is 3 seconds).

- When the switch is in FortLink mode, all ports are changed to have profiles with `auto-isl` enabled by default, and the portsʼ normal transmit interval is overridden by the `auto-isl-hello-timer` setting in that profile (the default is 3 seconds).

- The default-auto-isl LLDP profile, which is one of the two default LLDP profiles, has `auto-isl` enabled. Any port configured with the default-auto-isl profile will transmit LLDP PDUs every 3 seconds when the `auto-isl-hello-timer` option in that profile is set at the default of 3 seconds.

- The Time to Live (TTL) value sent in the LLDP PDUs is still based on the `tx-interval` and `tx-hold` values under `config switch lldp settings`, even if the transmit interval has been overridden by the `auto-isl-hello-timer` setting.

### LLDP global settings

Using the GUI:

1. Go to Switch > LLDP MED > Settings. 2. Select or clear Enable LLDP Transmit/Receive. 3. Select the management interface. 4. Enter a value in the Transmit Hold field.

<!-- page 186 -->

5. Enter the number of seconds for the transmit interval. 6. Select or clear Fast Start. If you select Fast Start, enter the number of seconds. 7. Select Update.

Using the CLI:

```
config switch lldp settings
   set status {enable | disable}
   set tx-hold <integer>
   set tx-interval <integer>
   set fast-start-interval <integer>
   set management-interface <layer-3 interface>
   set management-address {ipv4 | ipv6 | none}
end
```

| Variable | Description |
|---|---|
| status | Enable or disable |
| tx-hold | Number of tx-intervals before the local LLDP data expires (that is, the packet TTL (in seconds) is `tx-hold` times `tx-interval`). The range for tx-hold is 1 to 16, and the default value is 4. |
| tx-interval | Frequency of LLDP PDU transmission ranging from 5 to 4095 seconds (default is 30). |
| fast-start-interval | How often the FortiSwitch unit transmits the first four LLDP packets when a link comes up. The range is 2 to 5 seconds, and the default is 2 seconds. Set this variable to zero to disable fast start. |
| management-interface | Primary management interface advertised in LLDP and CDP PDUs. |
| management-address | Select whether to advertise an IPv4 address, an IPv6 address, or none. By default, both IPv4 and IPv6 addresses are advertised. |

### Setting the asset tag

To help identify the unit, LLDP uses the asset tag, which can be at most 32 characters. It will be added to the LLDP-MED inventory TLV (when that TLV is enabled):

```
config system global
   set asset-tag <string>
end
```

### Configuring the location table

Because mobile phones have no fixed addresses associated with them, calls to 911 need the location information provided in emergency location identifier numbers (ELINs). You need to first configure the location table used by LLDP-MED for enhanced 911 emergency calls and then configure the LLDP profile to use the location table.

<!-- page 187 -->

Using the GUI:

1. Go to System > Locations. 2. Select Add Location. 3. Required. In the Name field, enter a unique name for the location entry. 4. In the ELIN Number field, enter the ELIN, which is a unique phone number. The value must be no more than 31-characters long. 5. Enter the civic address. a. In the Additional field, enter additional location information, for example, `west wing`. b. In the Additional Code field, enter the additional country-specific code for the location. In Japan, use the Japan Industry Standard (JIS) address code. c. In the Block field, enter the neighborhood (Korea) or block d. In the Branch Road field, enter the branch road name. This value is used when side streets do not have unique names so that both the primary road and side street are used to identify the correct road e. In the Building field, enter the name of the building (structure) if the address includes more than one building, for example, `Law Library`. f. In the City field, enter the city (Germany), township, or shi (Japan). g. In the City Division field, enter the city division, borough, city district (Germany), ward, or chou (Japan). h. Required. In the Country field, enter the two-letter ISO 3166 country code in capital ASCII letters, for example, `US`, `CA`, `DK`, and `DE`. i. In the Country Subdivision field, enter the national subdivision (such as state, canton, region, province, or prefecture). In Canada, the subdivision is province. In Germany, the subdivision is state. In Japan, the subdivision is metropolis. In Korea, the subdivision is province. In the United States, the subdivision is state. j. In the County field, enter the county (Canada, Germany, Korea, and United States), parish, gun (Japan), or district (India). k. In the Direction field, enter `N`, `E`, `S`, `W`, `NE`, `NW`, `SE`, or `SW` for the leading street direction. l. In the Floor field, enter the floor number, for example, `4`. m. In the Landmark field, enter the nickname, landmark, or vanity address, for example, `UC Berkeley`. n. In the Language field, enter the ISO 639 language code used for the address information. o. In the Name field, enter the person or organization associated with the address, for example, `Fortinet` or `Textures Beauty Salon`. p. In the Number field, enter the street address, for example, `1560`. q. In the Number Suffix field, enter any modifier to the street address. For example, if the full street address is 1560A, enter `1560` for the number and `A` for the number suffix. r. In the Place Type field, enter the type of place, for example, `home`, `office`, or `street`. s. In the Post Office Box field, enter the post office box, for example, `P.O. Box 1543`. When the post-office-box value is set, the street address components are replaced with this value. t. In the Postal Community field, enter the postal community name, for example, `Alviso`. When the postal community name is set, the civic community name is replaced by this value. u. In the Primary Road field, enter the primary road or street name for the address. v. In the Road Section field, enter the specific section or stretch of a primary road. This field is used when the same street number appears more than once on the primary road. w. In the Room field, enter the room number, for example, `7A`. x. In the Script field, enter the script used to present the address information, for example, `Latn`. y. In the Seat field, enter the seat number in a stadium or theater or a cubicle number in an office or a booth in a trade show. z. In the Street field, enter the street (Canada, Germany, Korea, and United States).

<!-- page 188 -->

aa. In the Street Name Post Mod field, enter an optional part of the street name that appears after the actual street name. If the full street name is East End Avenue Extended, enter `Extended`. ab. In the Street Name Pre Mod field, enter an optional part of the street name that appears before the actual street name. If the full street name is Old North First Street, enter `Old`. ac. In the Street Suffix field, enter the type of street, for example, `Ave` or `Place`. Valid values are listed in the United States Postal Service Publication 28 [18], Appendix C. ad. In the Sub Branch Road field, enter the name of a street that branches off of a branch road. This value is used when the primary road, branch road, and subbranch road names are needed to identify the correct street. ae. In the Trailing Str Suffix field, enter `N`, `E`, `S`, `W`, `NE`, `NW`, `SE`, or `SW` for the trailing street direction. af. In the Unit field, enter the unit (apartment or suite), for example, `Apt 27`. ag. In the ZIP field, enter the postal or zip code for the address, for example, `94089-1345`. 6. Enter the GPS coordinates. a. Required. In the Altitude field, enter the vertical height of a location in feet or meters. The format is +/- floating-point number, for example, `117.47`. b. Select Feet or Meters for the unit of measurement for the altitude. c. For the Datum drop-down list, select which map is used for the location: WGS84, NAD83, or NAD83/MLLW. d. Required. In the Latitude field, enter the latitude. The format is floating point starting with +/- or ending with N/S, for example, `+/-16.67` or `16.67N`. e. Required. In the Longitude field, enter the longitude. The format is floating point starting with +/- or ending with E/W, for example, `+/-26.789` or `26.789E`. 7. Select Add.

Using the CLI:

```
config system location
   edit <name>
      config address-civic
         set additional <string>
         set additional-code <string>
         set block <string>
         set branch-road <string>
         set building <string>
         set city <string>
         set city-division <string>
         set country <string>
         set country-subdivision <string>
         set county <string>
         set direction <string>
         set floor <string>
         set landmark <string>
         set language <string>
         set name <string>
         set number <string>
         set number-suffix <string>
         set place-type <string>
         set post-office-box <string>
         set postal-community <string>
         set primary-road <string>
         set road-section <string>
         set room <string>
         set script <string>
         set seat <string>
         set street <string>
         set street-name-post-mod <string>
         set street-name-pre-mod <string>
         set street-suffix <string>
         set sub-branch-road <string>
         set trailing-str-suffix <string>
         set unit <string>
         set zip <string>
      end
      config coordinates
         set altitude <string>
         set altitude-unit {f | m}
         set datum {NAD83 | NAD83/MLLW | WGS84}
         set latitude <string>
         set longitude <string>
      end
      config elin-number
         set elin-number <number>
      end
```

<!-- page 189 -->
For example:

```
config system location
   edit Fortinet
      config address-civic
         set country "US"
         set language "English"
         set county "Santa Clara"
         set city "Sunnyvale"
         set street "Kifer"
         set street-suffix "Road"
         set number "899"
         set zip "94086"
         set building "1"
         set floor "1"
         set seat "1293"
      end
   next
   edit "Fortinet"
      config elin-number
         set elin-number "14082357700"
      end
   end
```

### Configuring LLDP profiles

LLDP profile contains most of the port-specific configuration. Profiles are designed to provide a central point of configuration for LLDP settings that are likely to be the same for multiple ports.

Three LLDP profiles are provided:

- `default`

- `default-auto-isl`—The `default-auto-isl` profile always has `auto-isl` enabled and rejects any configurations that attempt to disable it.

<!-- page 190 -->

- `default-dcbx`—The `default-dcbx` LLDP profile creates priority groups for lossy traffic, lossless traffic, and high-priority traffic. It also creates six Application Priority entries for Fibre Channel over Ethernet (FCoE) traffic using EtherType 0x8906, FCoE traffic using EtherType 0x8914, RDMA over Converged Ethernet (RoCE) version 1 traffic, RoCE version 2 traffic, Internet Small Computer Systems Interface (iSCSI) traffic using TCP port 860, and iSCSI traffic using TCP port 3260.

The provided LLDP profiles can be modified but not deleted.

### LLDP-MED network policies

LLDP-MED network policies cannot be deleted or added. To use a policy, set the med-tlvs field to include `network-policy` and the desired network policy to `enabled`. The VLAN values on the policy are cross-checked against the VLAN native and untagged attributes for any interfaces that contain physical-ports using this profile. The cross-check determines if the policy Type Length Value (TLV) should be sent (VLAN must be native or allowed) and if the TLV should mark the VLAN as tagged or untagged (VLAN is native, or is in untagged). The network policy TLV is automatically updated when either a switch interface changes VLAN configuration or a physical port is added to, or removed from, a trunk.

The FortiSwitch unit supports the following LLDP-MED TLVs:

- Inventory Management TLVs

- Location Identification TLVs

- Network Policy TLV

- Power Management TLVs

Refer to the Configuration deployment example on page 318.

### Custom TLVs (organizationally specific TLVs)

Custom TLVs are configured in their own subtable, available in each profile. They allow you to emulate the TLVs defined in various specifications by using their OUI and subtype and ensuring that the data is formatted correctly. You could also define a purely arbitrary custom TLV for some other vendor or for their company.

The “name” value for each custom TLV is neither used by nor has an effect on LLDP; it simply differentiates between custom TLV entries:

```
config custom-tlvs
   edit <TLVname_str>
      set information-string <hex-bytes>
      set oui <hex-bytes>
      set subtype <integer>
   next
```

The OUI value for each TLV must be set to three bytes. If just one of those bytes is nonzero it is accepted; any value other than "000" is valid. The subtype is optional and ranges from 0 (default) to 255. The information string can be 0 to 507 bytes, in hexadecimal notation.

The FortiSwitch unit does not check for conflicts either between custom TLV values or with standardized TLVs. That is, other than ensuring that the OUI is nonzero, the FortiSwitch unit does not check the OUI, subtype (or data) values entered in the CLI for conflicts with other Custom TLVs or with the OUI and subtypes of TLVs defined by the 802.1, 802.3, LLDP-MED, or other standards. While this behavior could cause LLDP protocol issues, it also allows a large degree of flexibility were you to substitute a standard TLV that is not supported yet.

<!-- page 191 -->

### 802.1 TLVs

Six 802.1 TLVs are supported in the LLDP profile:

- Enhanced Transmission Selection (ETS) configuration

- ETS recommendation

- Priority-based Flow Control (PFC) configuration

- Application Priority

- Port VLAN ID

- VLAN Name

By default, no 802.1 TLVs are enabled.

Use `app-prio` if you want to configure the Application Priority TLV in the LLDP profile. The Application Priority TLV is purely informational for DCBX peers.

Use `ets-config` for the ETS configuration TLV.

Use `ets-rec` for the ETS recommendation TLV.

Use `pfc-config` if you want to enable the PFC configuration TLV.

Use the `port-vlan-id` TLV to send the native VLAN of the port. This value is updated when the native VLAN of the interface representing the physical port changes or if the physical port is added to, or removed from, a trunk.

Use the `vlan-name` TLV to send the VLAN descriptions that are configured in the `set description` command under `config switch vlan`.

Using the VLAN Name TLV

The following are the requirements for using the VLAN Name TLV:

- The VLAN description is set in the `set description` command under `config switch vlan`.

- The `set 802.1-tlvs` command is set to `vlan-name`.

- The VLAN identifiers listed in the `set vlan-name-map` command are separated with commas and no spaces.

- The `vlan-name-map` configuration must be less than 4,096 characters.

- The port that uses the LLDP profile with the VLAN Name TLV is the same port advertising the VLAN names.

- The VLAN identifier is allowed on the port in the `config switch interface` command.

- A maximum of 10 VLAN names is supported.

To enable the VLAN Name TLV:

```
config switch lldp profile
   edit <LLDP_profile_name>
      set 802.1-tlvs vlan-name
      set vlan-name-map <single_VLANs_or_VLAN_ranges>
   next
end
```

For example:

```
 config switch lldp profile
   edit newprofile
       set 802.1-tlvs vlan-name
      set vlan-name-map 1,5,10-15
   next
end
```

<!-- page 192 -->
Using app-prio, ets-config, ets-rec, and pfc-config

When you use the `app-prio`, `ets-config`, `ets-rec`, and `pfc-config` TLVs, you need to set the following:

- `config switch lldp settings`

- `set lldp-profile <profile name>` (under `config switch physical-port`)

- `set lldp-status {tx-only | rx-only | tx-rx | disable}` (under `config switch physical-port`)

Using DCBX application priority

Data Center Bridging Exchange (DCBX) protocol application priority allows you to communicate the priority for various protocols. For example, the new `default-dcbx` LLDP profile creates six Application Priority entries for Fibre Channel over Ethernet (FCoE) traffic using EtherType 0x8906, FCoE traffic using EtherType 0x8914, RDMA over Converged Ethernet (RoCE) version 1 traffic, RoCE version 2 traffic, Internet Small Computer Systems Interface (iSCSI) traffic using TCP port 860, and iSCSI traffic using TCP port 3260.

The following are the requirements to use DCBX:

- DCBX only uses the 802.1p map profile (only `set trust-dot1p-map` under `config switch interface`).

An 802.1p map defines a mapping between IEEE 802.1p class of service (CoS) values (from incoming packets on a trusted interface) and the egress queue values. Values that are not explicitly included in the map will follow the default mapping, which maps each priority (0-7) to queue 7. If an incoming packet contains no CoS value, the switch assigns a CoS value of 0 (you can change this value using the `set default-cos` command under `config` `switch interface`).

- The FortiSwitch interface with DCBX enabled does not trust IP-DSCP at the same time on the same interface with trust Dot1p.

- Both the local switch port and the peer port must be configured to use IEEE DCBX.

Only DCBX defined in IEEE standard 802.1Q-2022 (which incorporates and consolidates IEEE 802.1Qaz) is supported.

To use DCBX application priority:

```
config switch lldp profile
   edit <DCBX LLDP profile>
      set 802.1-tlvs app-prio ets-config ets-rec pfc-config
      config dcbx-application-priority
         edit <application_name>
            set description <string>
            set priority <0-7>
            set protocol-id <integer>
            set sel-field {dscp | ether-type | tcp-or-udp-port | tcp-port | udp-port}
         next
      end
```

For example:

```
config switch lldp profile
   edit "dcbx-default"
      set 802.1-tlvs ets-config ets-rec pfc-config app-prio
      unset 802.3-tlvs
      set auto-isl disable
      set auto-isl-auth-identity "fortilink"
      set auto-isl-auth-reauth 3600
      set auto-isl-auth-user "Fortinet_Factory"
      set auto-isl-hello-timer 3
      set auto-isl-port-group 0
      set auto-isl-receive-timeout 60
      set auto-mclag-icl disable
      config dcbx-application-priority
         edit "FCoE_EtheyType_0x8914"
            set priority 3
            set protocol-id 35092
            set sel-field ether-type
         next
         edit "FCoE_EtherType_0x8906"
            set priority 3
            set protocol-id 35078
            set sel-field ether-type
         next
         edit "RoCEv1"
            set priority 3
            set protocol-id 35093
            set sel-field ether-type
         next
         edit "RoCEv2"
            set priority 3
            set protocol-id 4791
            set sel-field ether-type tcp-port udp-port
         next
         edit "iSCSI_Port_3260"
            set priority 3
            set protocol-id 3260
            set sel-field tcp-port
         next
         edit "iSCSI_Port_860"
            set priority 3
            set protocol-id 860
            set sel-field tcp-port
         next
      end
   next
end
```

<!-- page 193 -->
### 802.3 TLVs

There are three 802.3 TLVs that can be enabled or disabled:

- Efficient Energy Ethernet Config—This TLV sends whether energy-efficient Ethernet is enabled on the port. If this variable is changed, the sent value will reflect the updated value.

- Maximum Frame Size—This TLV sends the max-frame-size value of the port. If this variable is changed, the sent value will reflect the updated value.

- PoE+ Classification—This TLV sends whether there is software PoE negotiation on the port.

By default, no 802.3 TLVs are enabled.

<!-- page 194 -->

In the following example, you need to specify that the TLV sends the PoE classification of the port to power up an IP phone with expansion modules.

```
config switch lldp profile
   edit "phone-with-expansion-modules"
      set 802.3-tlvs power-negotiation <--------- must have
      ...
```

### Auto-ISL

The auto-ISL configuration that was formerly in the `switch physical-port` command has been moved to the `switch` `lldp-profile` command. All behavior and default values are unchanged.

### Assigning a VLAN to a port in the LLDP profile

You can configure the network policy of an LLDP profile to assign the specified VLAN to ports that use the LLDP profile. The VLAN is added as though it were configured in the `set allowed-vlans` setting in the `config switch interface` configuration.

This feature has the following requirements:

- The port cannot belong to a trunk or virtual wire.

- The port must have `lldp-status` set to `rx-only`, `tx-only`, or `tx-rx`.

- The port must have `private-vlan` set to `disabled`.

- LLDP must be enabled under the `config switch lldp settings` command.

- The `set med-tlvs network-policy` option must be set under the `config switch lldp profile` configuration.

- The `assign-vlan` option must be enabled in the `med-network-policy` configuration under the `config switch` `lldp profile` configuration.

- The VLAN assigned in the LLDP profile must be a valid VLAN.

Note:

- If the VLAN added to the interface by the LLDP profile is also listed under the `set untagged-vlans` configuration in the `config switch interface` command, the VLAN is added as untagged.

- If the VLAN added to the interface by the LLDP profile is also the native VLAN of the port, no changes occur.

- The LLDP service determines the contents of the network-policy TLV being sent based on the current state of the switch interface. If the LLDP VLAN assignment does not happen or the assigned VLAN is changed by another configuration (such as the `set untagged-vlans` configuration in `config switch interface`), the LLDP network policy TLVs being sent will reflect the actual state of the interface, not the configured value.

To specify a VLAN in the network policy of an LLDP profile:

```
config med-network-policy
   edit <policy_type_name>
      set status enable
      set assign-vlan enable
      set dscp <0-63>
      set priority <0-7>
      set vlan <0-4094>
   next
end
```

For example:

```
config med-network-policy
   edit default
   set status enable
   set assign-vlan enable
   set vlan 15
   set dscp 30
   set priority 3
   next
end
```

<!-- page 195 -->
### Configuring an LLDP profile for the port

Configure an LLDP profile for the port. By default, the port uses the default LLDP profile.

Using the GUI:

1. Go to Switch > LLDP-MED > Profiles. 2. Select Add Profile. 3. Enter a name for your LLDP profile. 4. If needed, select Port VLAN ID. 5. If needed, select one or more of the 802.3 TLVs: Efficient Energy Ethernet Config, PoE+ Classification, and Maximum Frame Size. 6. If needed, select Enable for Auto-ISL. 7. Enter the number of seconds for the Auto-ISL Hello Timer. 8. Enter the port group number for the Auto-ISL Port Group. 9. Enter the number of seconds for the Auto-ISL Receive Timeout. 10. If needed, select one or more of the MED TLVs: Inventory Management, Location Identification, Network Policy, and Power Management. 11. Select Add.

Using the CLI:

```
config switch lldp profile
   edit <profile>
      set 802.1-tlvs port-vlan-id
      set 802.3-tlvs max-frame-size
      set auto-isl {active | inactive}
      set auto-isl-hello-timer <1-30>
      set auto-isl-port-group <0-9>
      set auto-isl-receive-timeout <3-90>
      set auto-mclag-icl {enable | disable}
      set med-tlvs (inventory-management | location-identification | network-policy | power-
           management)
      config custom-tlvs
         edit <TLVname_str>
            set information-string <hex-bytes>
            set oui <hex-bytes>
            set subtype <integer>
         next
      config med-location-service
         edit address-civic
            set status {enable | disable}
            set sys-location-id <string>
         next
         edit coordinates
            set status {enable | disable}
            set sys-location-id <string>
         next
         edit elin-number
            set status {enable | disable}
            set sys-location-id <string>
         next
      config med-network-policy
         edit <policy_type_name>
            set status {enable | disable}
            set assign-vlan {enable | disable}
            set dscp <0-63>
            set priority <0-7>
            set vlan <0-4094>
         next
      end
```

<!-- page 196 -->
### Enabling LLDP on a port

To enable LLDP MED on a port, set the LLDP status to receive-only, transmit-only, or receive and transmit. The default value is TX/RX.

Using the GUI:

1. Go to Switch > Physical Ports. 2. Select a port and select Edit. 3. Select TX/RX, RX Only, TX Only, or Disable for the LLDP-MED status. 4. Select an LLDP profile. 5. Select Update.

Using the CLI:

```
config switch physical-port
   edit <port>
      set lldp-status (rx-only | tx-only | tx-rx | disable)
      set lldp-profile <profile name>
   next
end
```

### Checking the LLDP configuration

View the LLDP configuration settings using the GUI:

1. Go to Switch > LLDP-MED > Settings. 2. Make any changes that are needed. 3. Select Update.

<!-- page 197 -->

View the LLDP configuration settings using the CLI:

```
get switch lldp settings
status : enable
tx-hold : 4
tx-interval : 30
fast-start-interval : 2
management-interface: internal
```

View the LLDP profiles using the GUI:

1. Go to Switch > LLDP-MED > Profiles. 2. Select a profile and then select Edit. 3. Make any changes that are needed. 4. Select Update.

View the LLDP profiles using the CLI:

```
get switch lldp profile
== [ default ]
name: default 802.1-tlvs: 802.3-tlvs: med-tlvs: inventory-management network-policy
== [ default-auto-isl ]
name: default-auto-isl 802.1-tlvs: 802.3-tlvs: med-tlvs:
```

Use the following commands to display the LLDP  information about LLDP status or the layer-2 peers for this FortiSwitch unit:

```
get switch lldp (auto-isl-status | neighbors-detail | neighbors-summary | profile | settings |
      stats)
```

### Configuration deployment example

To configure LLDP:

1. Configure LLDP global configuration settings using the `config switch lldp settings` command. 2. Create LLDP profiles using the `config switch lldp profile` command to configure Type Length Values (TLVs) and other per-port settings. 3. Assign LLDP profiles to physical ports. 4. Apply VLAN to interface. (NOTE: LLDP profile values that are tied to VLANs will only be sent if the VLAN is assigned on the switch interface.) a. Configure the profile.

```
show switch lldp profile Forti670i
config switch lldp profile
   edit "Forti670i"
      config med-network-policy
         edit "voice"
            set dscp 46
            set priority 5
            set status enable
            set vlan 400
         next
         edit "guest-voice"
         next
         edit "guest-voice-signaling"
         next
         edit "softphone-voice"
         next
         edit "video-conferencing"
         next
         edit "streaming-video"
            set dscp 40
            set priority 3
            set status enable
            set vlan 400
         next
         edit "video-signalling"
         next
      end
   set med-tlvs inventory-management network-policy
next
end
```

<!-- page 198 -->
b. Configure the interface.

```
show switch interface port4
config switch interface
   edit "port4"
      set allowed-vlans 400
      set snmp auto
   next
end
```

c. Connect a phone with LLDP-MED capability to the interface. NOTE: Make certain the LLDP, Learning, and DHCP features are enabled.

```
show switch physical-port port4
config switch physical-port
   edit "port4"
      set lldp-profile "Forti670i"
      set speed auto
   next
end
```

d. Verify.

```
show switch lldp neighbor-det port4
Neighbor learned on port port4 by LLDP protocol
Last change 12 seconds ago
Last packet received 12 seconds ago
Chassis ID: 10.105.251.40 (ip)
System Name: FON-670i
System Description:
V12.740.335.12.B
Time To Live: 60 seconds
System Capabilities: BT
Enabled Capabilities: BT
MED type: Communication Device Endpoint (Class III)
MED Capabilities: CP
Management IP Address: 10.105.251.40
Port ID: 00:a8:59:d8:f1:f6 (mac)
Port description: WAN Port 10M/100M/1000M
IEEE802.3, Power via MDI:
Power devicetype: PD
PSE MDI Power: Not Supported
PSE MDI Power Enabled: No
PSE Pair Selection: Can not be controlled
PSE power pairs: Signal
Power class: 1
Power type: 802.3at off
Power source: Unknown
Power priority: Unknown
Power requested: 0
Power allocated: 0
LLDP-MED, Network Policies:
voice: VLAN: 400 (tagged), Priority: 5 DSCP: 46
voice-signaling: VLAN: 400 (tagged), Priority: 4 DSCP: 35
streaming-video: VLAN: 400 (tagged), Priority: 3 DSCP: 40
```

<!-- page 199 -->
### Checking LLDP details

Using the GUI:

Go to Switch > Monitor > LLDP.

### LLDP OIDs

Starting in FortiSwitchOS 6.2.2, the following object identifiers (OIDs) are supported by the LLDP management information base (MIB) file:

- .1.0.8802.1.1.2.1.1 (lldpConfiguration) o lldpMessageTxInterval o lldpMessageTxHoldMultiplier o lldpReinitDelay o lldpTxDelay o lldpNotificationInterval

- .1.0.8802.1.1.2.1.4.1 (lldpRemoteSystemsData.lldpRemTable) o lldpRemChassisIdSubtype o lldpRemChassisId o lldpRemPortSubtype o lldpRemPortId

- lldpRemPortDesc

- lldpRemSysName

- lldpRemSysDesc

- lldpRemSysCapSupported

- lldpRemSysCapEnabled

<!-- page 200 -->

- .1.0.8802.1.1.2.1.4.2 (lldpRemoteSystemsData.lldpRemManAddrTable) o lldpRemManAddrIfSubtype o lldpRemManAddrIfId o lldpRemManAddrOID
