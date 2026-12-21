---
product: "FortiManager"
version: "7.6.9"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/88744714-e847-11f1-831c-8acd96f18539/FortiManager-7.6.9-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/7.6.9/administration-guide"
chapter: "FortiAI"
title: "Using FortiAI"
pages: [867, 870]
---

# Using FortiAI

<!-- page 867 -->

The FortiAI assistant can be used to navigate the GUI and perform actions. It can also be used to answer questions and query data.

The FortiAI assistant is operated using prompts. You can use natural language to request actions or information from the FortiAI assistant. If you enter a prompt that the FortiAI assistant does not understand, it will ask for more details to clarify your request. Responses from the FortiAI assistant may also include suggestions and

<!-- page 868 -->

requests for you to consider. For example, after responding to a query for information, the FortiAI assistant may ask if you would like help performing a related action.

The FortiAI assistant's responses can include text, images, widgets, and data retrieved directly from your FortiManager environment. Some widgets provided by the assistant can include actions for the administrator to simplify the configuration and management of their environment. For example, the FortiAI assistant can help quarantine IoT devices.

If you log out, close, or reload your session, you will not be able to continue your current thread with the FortiAI assistant. For example, you will not be able to reference a chart created by the FortiAI assistant in the current thread after reloading.

FortiAI can also be used to support use of your FortiManager device by providing product knowledge and performance monitoring.

For product knowledge of FortiManager, FortiAI can respond to your prompts with smart summaries, including information about the product and instructions for use. For example, you can use the following prompts to gain insight:

- How can I setup an HA Cluster in the GUI or CLI?

- How can I create a read-only user with restricted permission in the GUI or CLI?

While FortiAI cannot currently perform any of these actions on your behalf (creating a HA cluster or a read-only user), it will provide summaries and instructions according to your requests.

**FortiAI capabilities**

The FortiAI assistant can also help with configuration and queries related to the following scenarios:

| **Generate scripts** | Generate CLI and Jinja scripts based on the administrator input. |
|---|---|
| **Provision and diagnose VPN** | Help write scripts to provision VPN topologies, add devices to an existing VPN, and check or diagnose the VPN tunnel status. |
| **Perform IoT device analysis** | Gather information and perform actions for IoT devices. The assistant can help with the following: **Provide** **Prerequisite** **Information** Inform you about the prerequisites needed for detect IoT devices through FortiGate devices. **Check** **Prerequisites** Check if the prerequisites for detecting IoT devices are met. **IoT Device** **Detect and** **Vulnerability** **Analysis** Gather information on IoT devices reported by FortiGates, pinpoint and analyze vulnerable devices detected, and offer detailed insights into these vulnerabilities. **Visualization** Generate a variety of charts to visualize the audit report |

| **Provide** **Prerequisite** **Information** | Inform you about the prerequisites needed for detect IoT devices through FortiGate devices. |
|---|---|
| **Check** **Prerequisites** | Check if the prerequisites for detecting IoT devices are met. |
| **IoT Device** **Detect and** **Vulnerability** **Analysis** | Gather information on IoT devices reported by FortiGates, pinpoint and analyze vulnerable devices detected, and offer detailed insights into these vulnerabilities. |
| **Visualization** | Generate a variety of charts to visualize the audit report |

<!-- page 869 -->

> **Generate** **Report** Generate a comprehensive report based on the detected IoT devices and user input. **Quarantine** **Device** Quarantine devices specified by the user.

| **Generate** **Report** | Generate a comprehensive report based on the detected IoT devices and user input. |
|---|---|
| **Quarantine** **Device** | Quarantine devices specified by the user. |

| **Configure the SD WAN overlay** | Help configure your SD-WAN overlay configuration using an SD- WAN Overlay Template using a network diagram or descriptive text. |
|---|---|

**Example of valid prompts:**

- What do I need to do to detect IoT devices through my FortiGates?

- Can you help me perform an IoT prerequisite check on my FortiGates?

- Generate a report of IoT devices in my network by vendor.

- Please quarantine the device with MAC address `xx:xx:xx:xx:xx:xx` on `FortiGate-A`.

- Help me create a firewall address of `<ip address>` and `<domain>`.

- Help me configure an SD-WAN overlay based on a network diagram.

The above examples use full sentences. However, in general, using more text means using more tokens. To more efficiently use tokens, keep your prompts concise. For more information about tokens, see FortiAI tokens on page 871.

The FortiAI assistant pane includes the following:

| **Section** | **Description** |
|---|---|
| **Toolbar** | Click an icon to perform the related action or open the related dialog. |

| **Restart Thread** | Restart the FortiAI chat thread. |
|---|---|
| **Data Mask** | Displays the *Original Text* and *Masked Text* for data that is being masked in the current session. The masked text is what is sent to the LLM to conceal the real information. See FortiAI data privacy on page 870. |
| **Download Chat** **History** | Download the current chat thread in HTML or PNG format. |
| **Close** | Close the FortiAI pane. This does not clear the current thread. You can continue the chat thread by re-opening the FortiAI assistant in the same session. |

| **Thread** | Displays your prompts and the FortiAI assistant’s responses for the current thread. At the bottom of responses from the FortiAI assistant, click the help icon to display the function callback results. |
|---|---|
| **Prompt** | Enter a prompt for the FortiAI assistant, and then click send. Alternatively, you can click the microphone icon to speak a prompt for the FortiAI assistant. |
| **Section** | **Description** |
|  | When available, suggested prompts display above the text box. You can click these suggestions to prompt the FortiAI assistant. |
| **Monthly token usage** | Displays the percentage of monthly tokens used for the current month. For more information, see FortiAI tokens on page 871. |

<!-- page 870 -->
