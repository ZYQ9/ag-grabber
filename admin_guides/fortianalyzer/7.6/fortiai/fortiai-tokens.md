---
product: "FortiAnalyzer"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/9b4333c5-e847-11f1-831c-8acd96f18539/FortiAnalyzer-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortianalyzer/7.6.9/administration-guide"
chapter: "FortiAI"
title: "FortiAI tokens"
pages: [426, 429]
---

# FortiAI tokens

<!-- page 426 -->

When FortiAnalyzer is licensed for FortiAI, the license will include a monthly entitlement for tokens that is shared by all FortiAI users.

### How token usage is calculated

Tokens are used in large language models (LLMs) to process text and quantify usage. Tokens usage is calculated using the following guidelines:

- When you use the FortiAI assistant, the text in both the prompt (input) and the response (output) is processed as tokens.

- While there is not a one-to-one relationship between words or characters and tokens, in general, more text in the query and response means using more tokens.

- Because the FortiAI assistant uses session history to inform it's responses, queries that are a part of a long session will use more tokens than new conversations.

Consider the following two queries:

- Can you show me all the log entries for the endpoint 10.10.10.10?

- Show logs for 10.10.10.10 (Past week).

<!-- page 427 -->

The total amount of tokens used in the above examples is based on input (prompt) plus output (response). The first prompt uses more text, which means it will use more tokens in the input. The first prompt will also generate a larger response from FortiAI because it asks for "all log entries" rather than limiting the response to logs from the "Past week" only. Thus, the first prompt will use a greater number of tokens in the output as well.

For example, see below for a simple calculation of tokens used for each query. Note that the number of tokens are for the example, and do not reflect actual amounts to be used by these queries.

- Tokens used by first query = 20 (input) + 2000 (output)

- Tokens used by second query = 10 (input) + 1000 (output)

It would also be important to consider how long the thread is when these queries are made. The longer the thread gets, the more the number of tokens will be consumed.

### Best practices

To ensure you are using your monthly allocation of tokens effectively, consider implementing best practices for FortiAI users. For example:

- Make your prompts concise and specific. In terms of token usage, the prompt "Can you show me all the log entries for endpoint 10.10.10.10 from the past week?" is less effective than "Show recent logs for 10.10.10.10 (Past week)" because the former prompt uses more text than the latter.

- Use filters in your prompts to receive concise and specific responses. For example, include time ranges or specify a limit for the number of results.

- Use words that relate to functions existing in FortiAnalyzer. For example, using "apply filter" or "generate report" concisely tells the FortiAI assistant what action is required.

- Leverage predefined datasets, charts, reports, and event handlers whenever possible. You can more efficiently use FortiAI by referencing existing tools in your prompts.

- Reference details in the existing thread when possible. This reduces redundancy and allows you to be concise and specific as you build upon previous prompts. However, note that the FortiAI assistant will not remember previous threads.

- Restart the AI assistant after 10 conversations if you don't need to keep the historical context.

### Viewing token usage

The monthly token usage is displayed at the bottom of the *FortiAI* pane in FortiAnalyzer. Mouse over the *Monthly tokens remaining* to view the following in a tooltip:

- *Current Chat Session Token Usage*

- *Remaining Monthly Tokens*

- *Entitled Monthly Tokens*

The *Entitled Monthly Tokens* included with your FortiAI license varies by FortiAnalyzer platform. Additional tokens are also available through FortiAI Token Top-up licenses for the FortiCare account.

The following fields are available when the FortiCare account that the device is registered to has additional tokens:

- Remaining Account Tokens

- Entitled Account Tokens

<!-- page 428 -->

The FortiAI Token Top-up license has been sunset; if you have existing contracts, these can still be used in the device. The FortiAI Token Top-up contracts provide additional tokens at the device level, rather than the FortiCare account level.

The following fields are also available in the tooltip when FortiAnalyzer has remaining top-up tokens from FortiAI Token Top-up contracts:

- *Remaining Topup Tokens*

- *Entitled Topup Tokens*

For example, in the image below, account-level tokens are available in addition to the monthly entitlement:

The monthly entitled tokens included with your FortiAI license varies by FortiAnalyzer platform. For additional tokens, you can purchase the FortiAI Token Top-up license. See Appendix D - FortiAI token entitlements for FortiAnalyzer on page 658.

You cannot add a FortiAI Token Top-Up license without already applying the FortiAI license to your FortiAnalyzer.

The account-level tokens will not be used when there are available remaining monthly entitled tokens. Once the *Remaining Monthly Tokens* reaches `0`, the *Remaining Account Tokens* will be used until the monthly entitlement resets.

For more information about monthly entitlements and additional account tokens, see Appendix D - FortiAI token entitlements for FortiAnalyzer on page 658.

You can confirm the FortiAI Token Top-up contract is applied using the following command in the CLI:

```
diagnose fmupdate dbcontract
```

The FortiAI Token Top-up contract and its expiration date is listed under `AITK` in the output. For example:

<!-- page 429 -->

```
diagnose fmupdate dbcontract
FAZVMSTM******* [SERIAL_NO]
  AccountID: *****
  Industry:
  Company:
             Fortinet Technologies (Canada) ULC.
  Contract:
             11
        AISN-1-06-20260207
        AITK-1-06-20260207
        COMP-1-20-20260130
        ENHN-1-20-20260130
        FMWR-1-06-20260130
        FOAS-1-06-20260130
        FRVS-1-06-20260130
        PBDS-1-06-20260130
        SOAR-1-06-20260130
        SPRT-1-20-20260130
        VMLS-1-06-20260130
  Contract Raw Data:
        Contract=AISN-1-06-20260207:0:500:500:0*AITK-1-06-20260207:0:2:2:0*COMP-1-20-
20260130:0:1:1:0*ENHN-1-20-20260130:0:1:1:0*FMWR-1-06-20260130:0:1:1:0*FOAS-1-06-
20260130:0:1:1:0*FRVS-1-06-20260130:0:1:1:0*PBDS-1-06-20260130:0:1:1:0*SOAR-1-06-
20260130:0:1:1:0*SPRT-1-20-20260130:0:1:1:0*VMLS-1-06-
20260130:0:500:500:0|AccountID=*****|Company=Fortinet Technologies (Canada) ULC.|UserID=1272266
```

The FortiAI Token Top-up license is also visible in the *License Information* widget in *Dashboards > Status*. See License Information widget on page 66.
