---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiAI"
title: "FortiAI tokens"
pages: [871, 873]
---

# FortiAI tokens

<!-- page 871 -->

When FortiManager is licensed for FortiAI, the license will include a monthly entitlement for tokens that is shared by all FortiAI users.

### How token usage is calculated

Tokens are used in large language models (LLMs) to process text and quantify usage. Tokens usage is calculated using the following guidelines:

- When you use the FortiAI assistant, the text in both the prompt (input) and the response (output) is processed as tokens.

- While there is not a one-to-one relationship between words or characters and tokens, in general, more text in the query and response means using more tokens.

- Because the FortiAI assistant uses session history to inform it's responses, queries that are a part of a long session will use more tokens than new conversations.

### Best practices

To ensure you are using your monthly allocation of tokens effectively, consider implementing best practices for FortiAI users. For example:

- Make your prompts concise and specific. In terms of token usage, the prompt "Can you please help me create a firewall address for 10.0.0.1 and another one for the domain awesome-domain.com?" is less effective than "Create firewall addresses for 10.0.0.1 and awesome-domain.com".

- Use filters in your prompts to receive concise and specific responses. For example, say that you want to create a site-to-site VPN based on an uploaded topology image.

- Use words that relate to functions existing in FortiManager. For example, using "quarantine device" concisely tells the FortiAI assistant what action is required.

- Reference details in the existing thread when possible. This reduces redundancy and allows you to be concise and specific as you build upon previous prompts. However, note that the FortiAI assistant will not remember previous threads.

### Viewing token usage

The monthly token usage is displayed at the bottom of the *FortiAI* pane in FortiManager. Mouse over the *Monthly tokens remaining* to view the following in a tooltip:

- *Remaining Monthly Tokens*

- *Entitled Monthly Tokens*

The *Entitled Monthly Tokens* included with your FortiAI license varies by FortiManager platform. Additional tokens are also available through FortiAI Token Top-up licenses for the FortiCare account.

The following fields are available when the FortiCare account that the device is registered to has additional tokens:

<!-- page 872 -->

- Remaining Account Tokens

- Entitled Account Tokens

The FortiAI Token Top-up license has been sunset; if you have existing contracts, these can still be used in the device. The FortiAI Token Top-up contracts provide additional tokens at the device level, rather than the FortiCare account level.

The following fields are also available in the tooltip when FortiManager has remaining top-up tokens from FortiAI Token Top-up contracts:

- *Remaining Topup Tokens*

- *Entitled Topup Tokens*

For example, in the image below, account-level and device-level top-up tokens are available in addition to the monthly entitlement:

The monthly entitled tokens included with your FortiAI license varies by FortiManager platform. For additional tokens, you can purchase the FortiAI Token Top-up license. See Appendix D - FortiAI token entitlements for FortiManager on page 1244.

You cannot add a FortiAI Token Top-Up license without already applying the FortiAI license to your FortiManager.

The account-level tokens will not be used when there are available remaining monthly entitled tokens. Once the *Remaining Monthly Tokens* reaches `0`, the *Remaining Account Tokens* will be used until the monthly entitlement resets.

For more information about monthly entitlements and additional account tokens, see Appendix D - FortiAI token entitlements for FortiManager on page 1244.

You can confirm the FortiAI Token Top-up contract is applied using the following command in the CLI:

```
diagnose fmupdate dbcontract
```

The FortiAI Token Top-up contract and its expiration date is listed under `AITK` in the output. For example:

```
diagnose fmupdate dbcontract
FMGVMSTM****** [SERIAL_NO]
  AccountID: *****
  Industry:
  Company:
             Fortinet
  Contract:
             8
        AISN-1-06-20260119
        AITK-1-06-20280119
        COMP-1-20-20260119
        ENHN-1-20-20260119
        FMWR-1-06-20260119
        FRVS-1-06-20260119
        SPRT-1-20-20260119
        VMLS-1-06-20260119
  Contract Raw Data:
        Contract=AISN-1-06-20260119:0:10000:10000:0*AITK-1-06-20280119:0:1:1:0*COMP-1-20-
20260119:0:1:1:0*ENHN-1-20-20260119:0:1:1:0*FMWR-1-06-20260119:0:1:1:0*FRVS-1-06-
20260119:0:1:1:0*SPRT-1-20-20260119:0:1:1:0*VMLS-1-06-
20260119:0:10000:10000:0|AccountID=*****|Company=Fortinet|UserID=1949079
```

<!-- page 873 -->
The FortiAI Token Top-up license is also visible in the *License Information* widget in *Dashboard*. See License Information widget on page 81.
