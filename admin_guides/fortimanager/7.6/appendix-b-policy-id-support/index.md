---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Appendix B - Policy ID support"
title: "Appendix B - Policy ID support"
pages: [1242, 1243]
---

# Appendix B - Policy ID support

<!-- page 1242 -->

FortiGate allows a `policy-id` value in the range of `0-4294967294`.

However, FortiManager only supports a range of `0–1071741824`. As a result, you can only import into FortiManager or create in FortiManager a policy item with a policy ID up to `1071741824`.

FortiManager has reserved all policy IDs >= `1071741825` for internal use, and current features use the following reserved policy ID ranges:

| **Item** | **FortiManager reserved policy ID range** |
|---|---|
| Policy block | 1071741825 - 1072741824 |
| VPN policy | 1072741825 - 1073741824 |
| Global header policy | 1073741825 - 1074741824 |
| Global footer policy | 1074741825 - 1075741824 |
| Internal & Future Use | 1075741825 - 4294967294 |

<!-- page 1243 -->
