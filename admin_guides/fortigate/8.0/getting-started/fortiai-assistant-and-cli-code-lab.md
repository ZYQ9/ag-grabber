---
product: "FortiOS"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/56049ab8-e8ee-11f1-831c-8acd96f18539/FortiOS-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortigate/8.0.3/administration-guide"
chapter: "Getting started"
title: "FortiAI assistant and CLI Code Lab"
pages: [95, 107]
---

# FortiAI assistant and CLI Code Lab

<!-- page 95 -->

FortiAI-Assist is embedded in FortiOS, and FortiOS includes the FortiAI assistant and CLI Code Lab tool to provide RAG-enhanced documentation support, automated diagnostic analysis, and CLI script execution.

Administrators can choose between FortiAI and OpenAI as the AI provider for FortiAI and CLI Code Lab. See Enabling FortiAI and accessing CLI Code Lab on page 97 for details.

With FortiAI and the required subscription, a monthly allotment of tokens is available for use, and additional tokens can be purchased as needed. With OpenAI, administrators can configure FortiAI to work directly with OpenAI for billing and tokens. See Requirements and tokens on page 95 for more information.

Administrator profiles control administrator access to FortiAI. See Access to FortiAI on page 4199.

This section includes the following topics:

- Requirements and tokens on page 95

- Enabling FortiAI and accessing CLI Code Lab on page 97

- FortiAI settings on page 100

- FortiAI examples on page 104

## Requirements and tokens

FortiAI-Assist is available on the following FortiGate models with internet access:

<!-- page 96 -->

| **FortiGate model** | **Required subscription** | **Available tokens** |
|---|---|---|
| FortiGate hardware with more than 2 GB RAM | FortiCare Premium support | Includes 2,000,000 starter tokens each month per device Additional tokens can be purchased and are shared among all FortiGate devices registered under the same FortiCare account. |

| FortiGate-VM S-series | FortiCare Premium support or one of the following: • Enterprise bundle • UTP bundle • ATP protection bundle |
|---|---|

FortiGate models with 2 GB RAM or less do not support FortiAI-Assist.

The available tokens and billing depend on the AI provider for FortiAI:

- With FortiAI as the AI provider, a monthly number of tokens is provided per device. Additional tokens can be purchased from Fortinet, and purchased tokens are shared among all FortiGate devices registered under the same FortiCare account. You can view token usage in FortiAI. See Checking token usage for FortiAI on page 101.

- With OpenAI as the AI provider, tokens are purchased from and billed to OpenAI. FortiAI does not provide any information about OpenAI token usage.

### How token usage is calculated

Tokens are used in large language models (LLMs) to process text and quantify usage. Token usage is calculated using the following guidelines:

- When you use the FortiAI assistant, the text in both the prompt (input) and the response (output) is processed as tokens.

- While there is not a one-to-one relationship between words or characters and tokens, in general, more text in the query and response means using more tokens.

- Because the FortiAI assistant uses session history to inform its responses, queries that are a part of a long session will use more tokens than new conversations.

### Best practices for managing token usage

To ensure you are using your monthly allocation of tokens effectively, consider implementing best practices for FortiAI users. For example:

- Make your prompts concise and specific. In terms of token usage, the prompt `Can you please help me` `create a firewall address for 10.0.0.1 and another one for the domain awesome-domain.com?` is less effective than `Create firewall addresses for 10.0.0.1 and awesome-domain.com`.

- Use filters in your prompts to receive concise and specific responses. For example, say that you want to create a site-to-site VPN based on an uploaded topology image.

- Use words that relate to functions existing in FortiOS. For example, using `quarantine device` concisely tells the FortiAI assistant what action is required.

<!-- page 97 -->

- Reference details in the existing thread when possible. This reduces redundancy and allows you to be concise and specific as you build upon previous prompts. However, note that the FortiAI assistant will not remember previous threads.

## Enabling FortiAI and accessing CLI Code Lab

FortiAI-Assist supports the following AI providers:

- FortiAI

- OpenAI

Administrators can choose the AI provider for FortiAI-Assist.

The following table summarizes the different options:

| **AI provider** | **Details** |
|---|---|
| FortiAI | • Optimized and tested by Fortinet • Uses tokens provided by Fortinet • Uses the following Fortinet documents for Retrieval-Augmented Generation (RAG) documentation support: • FortiOS Administration Guide • FortiOS CLI Reference • Answers technical questions by: • Reading logs directly from FortiGate • Analyzing debug output provided by administrators See Enabling FortiAI with FortiAI as AI provider on page 97 and Accessing CLI Code Lab on page 100. |
| OpenAI | Uses tokens and billing provided by OpenAI. See Enabling FortiAI with OpenAI as AI provider on page 98 and Accessing CLI Code Lab on page 100. |

You can also change the AI provider in FortiAI settings. See Selecting an AI model on page 102.

### Enabling FortiAI with FortiAI as AI provider

FortiAI can be enabled with FortiAI as the AI provider. This configuration includes a monthly allotment of tokens.

<!-- page 98 -->

**To enable FortiAI in the GUI:**

**1.** In the banner, click the *FortiAI* icon. The *AI Model Selection* dialog box appears.

**2.** Select *FortiAI* and click *OK*. FortiAI is displayed on the right side of the GUI.

### Enabling FortiAI with OpenAI as AI provider

FortiAI can be enabled with OpenAI as the AI provider. This option configures billing with OpenAI for tokens.

**To configure OpenAI as AI provider in the GUI:**

**1.** In the banner, click *FortiAI*. The *AI Model Selection* dialog box appears. **2.** Select *OpenAI* and complete the options.

<!-- page 99 -->

**3.** Click *OK*. FortiAI is displayed on the right side of the GUI powered by OpenAI instead of FortiAI.

The GUI always displays FortiAI regardless of the selected LLM.

**To configure OpenAI as AI provider in the CLI:**

```
config system admin
    edit "admin"
        set vdom "root"
        set accprofile "super_admin"
        set gui-llm-provider openai
        set openai-api-key xxx
        set openai-api-key-part2 yyy
        set openai-model "gpt-5.2"
        set openai-project-id "<project ID>"
        set openai-org-id "<organization ID>"
    next
end
```

<!-- page 100 -->
| **Option** | **Description** |
|---|---|
| `gui-llm-provider {fortiai` `\| openai}` | Select the LLM provider: • `fortiai`: Use FortiAI. • `openai`: Use OpenAI with your own OpenAI key. |
| `openai-api-key <string>` | Input the OpenAI password value. |
| `openai-api-key-part2` `<string>` | OpenAI API key part 2 for excess password value length. |
| `openai-model <string>` | OpenAI model name. |
| `openai-project-id <string>` | OpenAI project ID. |
| `openai-org-id <string>` | OpenAI organization ID. |

### Accessing CLI Code Lab

The CLI Code Lab is available from the FortiOS GUI banner and from FortiAI, and it can be used to generate, edit, and execute CLI commands for configuring FortiGate.

When FortiAI uses FortiAI as the AI provider, the following FortiOS documents are used to provide answers: FortiOS Administration Guide, FortiOS CLI Reference. FortiAI also checks its answers against the FortiGate to ensure the results are suitable for the specific model.

**To access CLI Code Lab:**

**1.** Use one of the following methods:

- From the FortiOS GUI banner, click *CLI Console > CLI Code Lab*.

- When FortiAI returns commands, an *Edit* button is available to open the commands in CLI Code Lab for editing.

## FortiAI settings

In FortiAI, the following options are available under *Settings*:

- *Chat history* icon

- *Settings* icon

<!-- page 101 -->

| **Option** | **Description** |
|---|---|
| Chat history | Use to display a list of chat history. Click an item in the list to access it. See Accessing FortiAI chat history on page 103for details. |

| Settings | Settings | Use to check token usage for FortiAI and set the chat message history length. Available when FortiAI is the AI provider. See Checking token usage for FortiAI on page 101. |
|---|---|---|

| Select AI model | Use to select one of the following AI providers for FortiAI-Assist: • FortiAI • OpenAI See Selecting an AI model on page 102. |
|---|---|
| Export chat | Use to export FortiAI chats and threads to a JSON file. See Exporting FortiAI chats and threads on page 103. |

You can also enable/disable data masking in chat queries and responses. See Masking sensitive data in chat on page 103.

### Checking token usage for FortiAI

When FortiAI is the AI provider, you can check token usage in FortiAI settings. When monthly tokens are fully consumed, FortiAI access is temporarily suspended until the next monthly cycle begins. See also How token usage is calculated on page 96.

How much message history FortiAI sends with each new query in the same thread to the AI provider affects token usage. In FortiAI settings, the *Message history* field specifies the maximum number of words to include in message history. (The AI provider converts words to tokens.)

When you enter a query in FortiAI, the entire thread history is sent to the AI provider as context. When the thread history reaches the *Message history* limit, the history is compressed. Compressed history loses some information and is therefore less accurate.

<!-- page 102 -->

A large history uses more allocated capacity for each query, and a small history may reduce the accuracy of the response because it provides too little context. It is recommended to start with the default setting.

**To check FortiAI token usage:**

**1.** In FortiAI, click *Settings > Settings*. The *Settings* are displayed.

**2.** The *Starter tokens* box displays the percentage of used tokens. **3.** The *Message history* field displays how much message history FortiAI sends with each new query in the same thread to the AI provider. **4.** Click *OK*.

### Selecting an AI model

FortiAI-Assist supports the following AI providers:

- FortiAI

- OpenAI

Administrators can choose the AI provider for FortiAI-Assist.

See Enabling FortiAI and accessing CLI Code Lab on page 97 for more information about each AI provider.

**To select an AI model:**

**1.** In FortiAI, click *Settings > Select AI model*. The *AI Model Selection* dialog box is displayed.

<!-- page 103 -->

**2.** Set *Provider* to *FortiAI* or *OpenAI*. **3.** Click *OK*.

### Exporting FortiAI chats and threads

You can export the following history from FortiAI to a JSON file:

- Chat: the current conversation

- Thread: the current conversation plus details, such as timestamps, message IDs, and so on

**To export chats and threads:**

**1.** In FortiAI, click the *Settings > Export chat*, and select either *Export chat* or *Export thread*. A JSON file is downloaded to your local device.

### Accessing FortiAI chat history

The *Chat history* button lets you view a list of chat history. You can click any entry in the list to view the thread.

**To use chat history:**

**1.** In FortiAI, click the *Chat history* button.

A list of chat history is displayed.

**2.** Click any item in the list to view the thread.

### Masking sensitive data in chat

Sensitive data can be masked in FortiAI before it is sent to the AI provider. When data masking is enabled, a placeholder replaces sensitive data, such as IP addresses, MAC addresses, email addresses, phone numbers, URLs, and so on, before the data is sent to the AI provider.

<!-- page 104 -->

Disclaimer: Inputs may be transmitted to the selected AI provider for processing. While the system masks certain known sensitive data (for example, IP addresses), administrators must not submit confidential, personal, or regulated information.

A checkmark displays in the FortiAI chat window when data masking is enabled:

An X displays in the FortiAI chat window when data masking is disabled:

Click the icon to enable/disable data masking.

## FortiAI examples

This section includes the following examples:

- Example 1: use FortiAI to troubleshoot FortiGate on page 104

- Example 2: use OpenAI to configure FortiGate on page 105

### Example 1: use FortiAI to troubleshoot FortiGate

In this example, IPsec site-to-site VPN is configured between two FortiGates, but the tunnel is down. You can use FortiAI to help troubleshoot the issue.

**To use FortiAI to troubleshoot:**

**1.** Enable FortiAI as the AI provider. See Enabling FortiAI with FortiAI as AI provider on page 97. **2.** In the FortiAI chat window, enter the request: `troubleshoot issue ipsec vpn tunnel to-headoffice is` `down`. **3.** FortiAI returns CLI commands to collect IKE debug logs as well as some suggested solutions.

<!-- page 105 -->

**4.** In a separate SSH session, run the commands, collect the log output, and paste the output in the chat window. **5.** FortiAI analyzes the log and returns the results in order with the most common cause listed first: Your debug is definitive: IKEv2 AUTH fails at PSK authentication:

- authentication failed

- PSK auth failed: probable pre-shared key mismatch

- initiator receives AUTHENTICATION_FAILED

### Example 2: use OpenAI to configure FortiGate

In this example, FortiAI is configured to use OpenAI as the AI provider. FortiAI is used to configure FortiGate to block social media by creating a web filter profile and updating a firewall policy to use the web filter profile.

<!-- page 106 -->

**To use OpenAI to configure FortiGate:**

**1.** Enable OpenAI as the AI provider. See Enabling FortiAI with OpenAI as AI provider on page 98. **2.** In the FortiAI chat window, enter the request: `configure this fgt to block social media by` `webfilter`. **3.** FortiAI returns CLI commands for a web filter profile and firewall policy configuration.

**4.** Enter more information, such as the LAN interface name or existing policy ID. For example, enter: `lan interface port2. wan interface port1. update existing policy 1 instead` `of creating a new one`. FortiAI uses the additional information to return tuned CLI commands.

**5.** On the bottom-right, click *Edit* to open the *CLI Code Lab*. In the left pane of the CLI Code Lab, edit the CLI commands as needed. **6.** Click *Execute*. A *Confirm* dialog box is displayed.

<!-- page 107 -->

**7.** Click *OK* to execute the commands. The output is printed in the right pane of the CLI Code Lab. **8.** Click *Commit changes* to save the configuration changes.
