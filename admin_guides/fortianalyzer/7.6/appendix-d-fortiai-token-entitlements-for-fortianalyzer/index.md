---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "Appendix D - FortiAI token entitlements for FortiAnalyzer"
title: "Appendix D - FortiAI token entitlements for FortiAnalyzer"
pages: [658, 661]
---

# Appendix D - FortiAI token entitlements for FortiAnalyzer

<!-- page 658 -->

The monthly token allocation for the FortiAI license varies by FortiAnalyzer platform. In addition to the monthly token entitlements, you can also purchase the FortiAI Assistant token top-up license for the FortiCare account.

For information about FortiAI tokens, see FortiAI tokens on page 426.

**Tokens per FortiAnalyzer appliance**

| **FortiAnalyzer appliance** | **Total monthly entitled tokens** |
|---|---|
| FortiAnalyzer-150G | 1000000 |
| FortiAnalyzer-300G | 2249862 |
| FortiAnalyzer-810G | 5440628 |
| FortiAnalyzer-1000G | 7498984 |
| FortiAnalyzer-3000G | 13097396 |
| FortiAnalyzer-3100G | 13097396 |
| FortiAnalyzer-3510G | 26532226 |
| FortiAnalyzer-3700G | 35041552 |
| FortiAnalyzer-BigData 4500F | 72489382 |
| FortiAnalyzer-BigData 4500G | 72489382 |

**Tokens per FortiAnalyzer-VMS**

| **SKU** | **GB/Day of logs** | **Total monthly entitled** **tokens** |
|---|---|---|
| FC1-10-AZVMS-1118-01-DD | 5 | 105128 |
| FC2-10-AZVMS-1118-01-DD | 50 | 759280 |
| FC3-10-AZVMS-1118-01-DD | 500 | 1460068 |

**Tokens per FortiAnalyzer-VM**

| **SKU** | **GB/Day of logs** | **Total monthly entitled** **tokens** |
|---|---|---|
| FC1-10-LV0VM-1118-02-DD | 1 - 6 | 140166 |
| **SKU** | **GB/Day of logs** | **Total monthly entitled** **tokens** |
| FC2-10-LV0VM-1118-02-DD | 1 - 11 | 420498 |
| FC3-10-LV0VM-1118-02-DD | 1 - 26 | 1518560 |
| FC4-10-LV0VM-1118-02-DD | 1 - unlimited | 26117636 |
| FC5-10-LV0VM-1118-02-DD | 1 - 101 | 4088274 |
| FC6-10-LV0VM-1118-02-DD | 1 - 501 | 5840258 |
| FC7-10-LV0VM-1118-02-DD | 1 - 2001 | 23361034 |

<!-- page 659 -->

**Tokens per FortiAnalyzer Cloud**

| **SKU** | **GB/Day of logs** | **Total monthly entitled** **tokens** |
|---|---|---|
| FC1-10-AZCLD-1118-01-DD | 5 | 105128 |
| FC2-10-AZCLD-1118-01-DD | 50 | 759280 |
| FC3-10-AZCLD-1118-01-DD | 500 | 1460068 |

**FortiAI Token Top-up (device-level)**

| **SKU** | **Total tokens** |
|---|---|
| FC1-10-AITAZ-1089-02-DD | 500000 per seat |

When you purchase multiple contracts, the activation date of each subsequent contract will be set from the end date of the previous. This is automatically set if the contracts are bought at the same time or if the subsequent contracts are bought before the previous contract expires. For example:

| **Contract** | **Activation Date** | **Expiration Date** |
|---|---|---|
| First contract | 2025-01-16 | 2026-01-16 |
| Second contract | 2026-01-16 | 2027-01-16 |
| Third contract | 2027-01-16 | 2028-01-16 |

You can confirm the FortiAI Token Top-up contract is applied using the following command in the CLI. The FortiAI Token Top-up contract and its expiration date is listed under `AITK` in the output.

```
diagnose fmupdate dbcontract
```

To merge multiple contracts and increase the number of top-up tokens within a single activation period, contact the FortiCare team for assistance with a co-term purchase.

<!-- page 660 -->

**FortiAI Assistant Token Top-up (account-level)**

This license is applied to the FortiCare account. The additional tokens are shared between all devices with a valid AISN contract registered to the FortiCare account. For example, if the FortiCare account has a registered FortiAnalyzer and FortiManager, both with valid AISN contracts for the FortiAI Assistant, the additional tokens can be used by either of these products. The additional tokens are only used once the device's monthly entitled tokens reaches 0. For more information, see FortiAI tokens on page 426.

| **SKU** | **Total tokens** |
|---|---|
| LIC-FAITOKEN-1M | 1000000 |
| LIC-FAITOKEN-5M | 5000000 |
| LIC-FAITOKEN-10M | 10000000 |

These SKUs are stackable and can be mixed. For example, you can stack three LIC-FAITOKEN-1M licenses and one LIC-FAITOKEN-5M license for eight million additional tokens.

Any unused tokens from these SKUs will expire if not used within three years of activation.

<!-- page 661 -->

www.fortinet.com

Copyright© 2026 Fortinet, Inc. All rights reserved. Fortinet®, FortiGate®, FortiCare® and FortiGuard®, and certain other marks are registered trademarks of Fortinet, Inc., and other Fortinet names herein may also be registered and/or common law trademarks of Fortinet. All other product or company names may be trademarks of their respective owners. Performance and other metrics contained herein were attained in internal lab tests under ideal conditions, and actual performance and other results may vary. Network variables, different network environments and other conditions may affect performance results. Nothing herein represents any binding commitment by Fortinet, and Fortinet disclaims all warranties, whether express or implied, except to the extent Fortinet enters a binding written contract, signed by Fortinet’s Chief Legal Officer, with a purchaser that expressly warrants that the identified product will perform according to certain expressly-identified performance metrics and, in such event, only the specific performance metrics expressly identified in such binding written contract shall be binding on Fortinet.
