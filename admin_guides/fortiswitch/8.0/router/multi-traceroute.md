---
product: "FortiSwitchOS"
version: "8.0.2"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8593316c-d48a-11f1-8c5a-8e4c95ff11ac/FortiSwitchOS-8.0.2-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/8.0.2/fortiswitchos-administration-guide"
chapter: "Router"
title: "Multi-traceroute"
pages: [541, 543]
---

# Multi-traceroute

<!-- page 541 -->

Starting in FortiSwitchOS 7.2.0, you can use the CLI for multiple path traceroute, which allows you to find all the routers that perform load balancing between the FortiSwitch unit and destination.

Starting in FortiSwitchOS 7.2.1, you can use the Router > Multi-Traceroute page for multiple path traceroute.

To run multiple path traceroute in the GUI:

1. Go to Router > Multi-Traceroute.

2. In the IP/Address/Hostname field, enter the IPv4 or IPv6 address or the hostname to test the connection to.

3. In the Flow ID field, select the flow identifier to use.

If you entered an IPv4 address to test, you can select icmp-chk, icmp-dst, tcp-dst, tcp-sport, udp-dst, or udp-sport. The default value is udp-sport.

If you entered an IPv6 address to test, you can select icmp-chk, icmp-dst, icmp-fl, icmp-tc, tcp-dst, tcp-fl, tcp-sport, tcp-tc, udp-dst, udp-fl, udp-sport, or udp-tc. The default value is udp-sport.

4. Select 90, 95, or 99 for the confidence percentage.

5. In the Max TTL field, enter the maximum number of hops to test.

The range of values is 0-255. The default is 30.

<!-- page 542 -->

6. Click Execute.

7. Click Show CLI if you want to see the results in the CLI.

8. Click Cancel if you want to stop the multiple path traceroute.

To run multiple path traceroute in the CLI:

```
execute mtraceroute <IP_address> <confidence_level> <flow_ID> <maximum_hops>
```

<!-- page 543 -->
| Variable | Description |
|---|---|
| <IP_address> | Enter the IP address to test the connection to. |
| <confidence_level> | Select the confidence level in percent. You can select `90`, `95`, or `99`. The default value is `95`. |
| <flow_ID> | Select the flow identifier to use. If you selected an IPv4 address to test, you can select `icmp-chk`, `icmp-` `dst`, `udp-sport`, `udp-dst`, `tcp-sport`, or `tcp-dst` as the flow identifier with `udp-sport` as the default value. If you selected an IPv6 address to test, you can select `icmp-chk`, `icmp-` `dst`, `icmp-fl`, `icmp-tc`, `udp-sport`, `udp-dst`, `udp-fl`, `udp-tc`, `tcp-` `sport`, `tcp-dst`, `tcp-fl`, or `tcp-tc` as the flow identifier with `udp-` `sport` as the default value. |
| <maximum_hops> | Enter the maximum number of hops to test. The range of values is 0- 255. The default is 30. |

For example:

```
S108FFTV21000010 # execute mtraceroute 1.2.3.4 90 icmp-chk 50
Run mtraceroute to 1.2.3.4 - max-ttl: 50, flow-id: icmp-chk, confidence: 90
0
   root:
          10.105.201.133 (0.767220 ms)
1
   10.105.201.133:
                    192.168.201.1 (0.296219 ms)
2
   192.168.201.1:
                   10.64.254.33 (0.306219 ms)
3
   10.64.254.33:
                  96.45.36.3 (0.501219 ms)
4
   96.45.36.3:
                *
...
```
