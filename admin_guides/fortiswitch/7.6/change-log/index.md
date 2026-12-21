---
product: "FortiSwitchOS"
version: "7.6.7"
guide: "FortiSwitchOS Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9c663509-50a3-11f1-a33a-02356ffb40d9/FortiSwitchOS-7.6.7-Administration_Guide%E2%80%94Standalone_Mode.pdf"
source_page: "https://docs.fortinet.com/document/fortiswitch/7.6.7/fortiswitchos-administration-guide"
chapter: "Change log"
title: "Change log"
pages: [9, 10]
---

# Change log

<!-- page 9 -->

| Date | Change Description |
|---|---|
| June 30, 2026 | Initial release for FortiSwitchOS 7.6.7 |
| July 10, 2026 | Added a note at the beginning of Creating an ACL ingress policy on page 296. |
| July 16, 2026 | Updated the following note in Notes on page 314: “Multicast addresses with a destination of 239.x.x.x will flood within the VLAN. This issue affects the FS-110G-FPOE, FS-124F, FS-124F-POE, FS-124F-FPOE, FS-124G, FS-124G-FPOE, FS-148F, FS-148F-POE, and FS-148F-FPOE models. To work around this issue, add a static group of 239.x.x.x in the IGMP-GQ port if there are multicast sources in the local switch for the FS-124F, FS-148F, FS-124G, and FS- 110G models. Adding the 239.x.x.x group makes it a joined group, so the switch will not flood the multicast addresses as well-known groups.” to the following: “The FS-4xxE models use a software development kit that has a defect in handling 224.0.0.2-239.0.0.2 addresses. Do not use these multicast groups for all FS-4xxE models.” |
| August 4, 2026 | Updated the following note in Notes on page 314: “The FS-4xxE models use a software development kit that has a defect in handling 224.0.0.2-239.0.0.2 addresses. Do not use these multicast groups for all FS-4xxE models.” to the following: “The FS-4xxE models use a software development kit that has a defect in handling x.0.0.2 multicast groups. Do not use these multicast groups for all FS-4xxE models.” |
| August 7, 2026 | Added the 348G and 348G-FPOE models to the platform differences table at the beginning of Mirror on page 330. |
| September 3, 2026 | Removed SCP from Profiles on page 81. |
| September 23, 2026 | Made the following changes: • Updated the “Maximum number of MAC sessions per switch” table at the beginning of Port security on page 189. • Added the 324G and 324G-FPOE models to the platform differences table at the beginning of Mirror on page 330. |
| November 23, 2026 | Added the following note to Configuring PoE in the CLI on page 147: “NOTE: The FS-M426E-FPOE model can provide 60 W using the 802.3at standard with four wire pairs. However, it does not support the 802.3bt PoE standard, which is required by the latest FortiAP models.” |
| December 4, 2026 | Updated Notes on page 233 and Configuring RadSec on page 234. |

<!-- page 10 -->
