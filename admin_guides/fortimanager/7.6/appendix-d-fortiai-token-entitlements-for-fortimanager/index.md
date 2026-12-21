---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "Appendix D - FortiAI token entitlements for FortiManager"
title: "Appendix D - FortiAI token entitlements for FortiManager"
pages: [1244, 1246]
---

# Appendix D - FortiAI token entitlements for FortiManager

<!-- page 1244 -->

The monthly token allocation for the FortiAI license varies by FortiManager platform. In addition to the monthly token entitlements, you can also purchase the FortiAI Assistant token top-up license for the FortiCare account.

For information about FortiAI tokens, see FortiAI tokens on page 871.

**Tokens per FortiManager appliance**

| **FortiManager appliance** | **SKU** | **Total monthly entitled tokens** |
|---|---|---|
| FortiManager-200G | FC-10-M200G-1118-02-DD | 3000000 |
| FortiManager-410G | FC-10-FM41G-1118-02-DD | 11074668 |
| FortiManager-1000G | FC-10-FM1KG-1118-02-DD | 28254584 |
| FortiManager-3000G | FC-10-M03KG-1118-02-DD | 35549706 |
| FortiManager-3100G | FC-10-FM31G-1118-02-DD | 35549706 |
| FortiManager-3700G | FC-10-M3K7G-1118-02-DD | 74605088 |

**Tokens per FortiManager-VMS**

| **SKU** | **Total monthly entitled tokens** |
|---|---|
| FC1-10-FMGVS-1118-01-DD | 63998 |
| FC2-10-FMGVS-1118-01-DD | 511942 |
| FC3-10-FMGVS-1118-01-DD | 4478110 |

**Tokens per FortiManager-VM**

| **SKU** | **Total monthly entitled tokens** |
|---|---|
| FC1-10-M3004-1118-02-DD | 251698 |
| FC2-10-M3004-1118-02-DD | 2013576 |
| FC3-10-M3004-1118-02-DD | 6292426 |
| FC4-10-M3004-1118-02-DD | 17870488 |
| FC5-10-M3004-1118-02-DD | 63175950 |
| FC6-10-M3004-1118-02-DD | 126100204 |
| FC7-10-M3004-1118-02-DD | 139971226 |

<!-- page 1245 -->

**Tokens per FortiManager Cloud**

| **SKU** | **Total monthly entitled tokens** |
|---|---|
| FC1-10-MVCLD-1118-DD | 140166 |
| FC2-10-MVCLD-1118-DD | 420498 |
| FC3-10-MVCLD-1118-DD | 1518560 |

**FortiAI Token Top-up (device-level)**

| **SKU** | **Total tokens** |
|---|---|
| FC1-10-AITMG-1089-02-DD | 500000 per seat |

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

**FortiAI Assistant Token Top-up (account-level)**

This license is applied to the FortiCare account. The additional tokens are shared between all devices with a valid AISN contract registered to the FortiCare account. For example, if the FortiCare account has a registered FortiAnalyzer and FortiManager, both with valid AISN contracts for the FortiAI Assistant, the additional tokens can be used by either of these products. The additional tokens are only used once the device's monthly entitled tokens reaches 0. For more information, see FortiAI tokens on page 871.

| **SKU** | **Total tokens** |
|---|---|
| LIC-FAITOKEN-1M | 1000000 |
| LIC-FAITOKEN-5M | 5000000 |
| LIC-FAITOKEN-10M | 10000000 |

These SKUs are stackable and can be mixed. For example, you can stack three LIC-FAITOKEN-1M licenses and one LIC-FAITOKEN-5M license for eight million additional tokens.

Any unused tokens from these SKUs will expire if not used within three years of activation.

<!-- page 1246 -->
