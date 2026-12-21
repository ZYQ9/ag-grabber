---
product: "FortiManager"
version: "8.0.3"
guide: "Administration Guide"
source_pdf: "https://fortinetweb.s3.amazonaws.com/docs.fortinet.com/v2/attachments/8229098b-e847-11f1-831c-8acd96f18539/FortiManager-8.0.3-Administration_Guide.pdf"
source_page: "https://docs.fortinet.com/document/fortimanager/8.0.3/administration-guide"
chapter: "FortiAI"
title: "Using FortiAI"
pages: [981, 983]
---

# Using FortiAI

<!-- page 981 -->

The FortiAI assistant can be used to navigate the GUI and perform actions. It can also be used to answer questions and query data.

The FortiAI assistant is operated using prompts. You can use natural language to request actions or information from the FortiAI assistant. If you enter a prompt that the FortiAI assistant does not understand, it will ask for more details to clarify your request. Responses from the FortiAI assistant may also include suggestions and requests for you to consider. For example, after responding to a query for information, the FortiAI assistant may ask if you would like help performing a related action.

The FortiAI assistant's responses can include text, images, widgets, and data retrieved directly from your FortiManager environment. Some widgets provided by the assistant can include actions for the administrator to simplify the configuration and management of their environment. For example, the FortiAI assistant can help quarantine IoT devices.

If you log out, close, or reload your session, you will not be able to continue your current thread with the FortiAI assistant. For example, you will not be able to reference a chart created by the FortiAI assistant in the current thread after reloading.

FortiAI can also be used to support use of your FortiManager device by providing product knowledge and performance monitoring.

<!-- page 982 -->

For product knowledge of FortiManager, FortiAI can respond to your prompts with smart summaries, including information about the product and instructions for use. For example, you can use the following prompts to gain insight:

- How can I setup an HA Cluster in the GUI or CLI?

- How can I create a read-only user with restricted permission in the GUI or CLI?

**FortiAI capabilities**

FortiAI utilizes several task-scoped agents to deliver its core capabilities. Each agent is designed to assist with specific activities by understanding the management environment and performing administrative tasks on your behalf.

For more information on the available agents and the types of scope of each agent, see FortiAI agents on page 983.

**Examples of valid prompts**

A valid prompt is a clear, well-defined question that the FortiAI assistant can easily interpret and process. It should be specific and relevant to the data or queries the FortiAI assistant is designed to handle.

Example of valid prompts:

- What do I need to do to detect IoT devices through my FortiGates?

- Can you help me perform an IoT prerequisite check on my FortiGates?

- Generate a report of IoT devices in my network by vendor.

- Quarantine the device with MAC address `xx:xx:xx:xx:xx:xx` on `FortiGate-A`.

- Create a firewall address of `<ip address>` and `<domain>`.

- Help me configure an SD-WAN overlay based on a network diagram.

FortiAI displays suggested prompts when a new chat begins and after each agent response, providing quick, contextual options for starting or continuing a conversation. See FortiAI agents on page 983.

The above examples use full sentences. However, in general, using more text means using more tokens. To more efficiently use tokens, keep your prompts concise. For more information about tokens, see FortiAI tokens on page 991.

**The FortiAI pane**

The FortiAI assistant pane includes the following:

| **Section** | **Description** |
|---|---|
| **Toolbar** | Click an icon to perform the related action or open the related dialog. |

| **New Chat** | Start a new chat session. |
|---|---|
| **Masked Data** | Displays the *Original Text* and *Masked Text* for data that is being masked in the current session. The masked text is what is sent to the LLM to conceal the real information. See FortiAI data privacy on page 987. |
| **Section** | **Description** |

| **Download Chat** **History** | Download the current chat thread in HTML or PNG format. |
|---|---|
| **Close** | Close the FortiAI pane. This does not clear the current thread. You can continue the chat thread by re-opening the FortiAI assistant in the same session. |

| **Thread** | Displays your prompts and the FortiAI assistant’s responses for the current thread. At the bottom of responses from the FortiAI assistant, click the help icon to display the function callback results. |
|---|---|
| **Prompt** | Enter a prompt for the FortiAI assistant, and then click send. Alternatively, you can click the microphone icon to speak a prompt for the FortiAI assistant. When available, suggested prompts display above the text box. You can click these suggestions to prompt the FortiAI assistant. |
| **Select FortiAI Agent** | Select a FortiAI agent to use. FortiAI agents are task-scoped agents, each designed to assist with specific core activities such as policy management, CLI script creation, and more. |
| **Send Feedback** | Send feedback for the FortiAI service. See Submitting feedback for FortiAI on page 1034. |
| **Monthly token usage** | Displays the percentage of monthly tokens used for the current month. For more information, see FortiAI tokens on page 991. |

<!-- page 983 -->
