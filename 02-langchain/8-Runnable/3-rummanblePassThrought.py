from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel, RunnablePassthrough



from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic( model_name="claude-haiku-5-5")

templateGetTopics = PromptTemplate(
    template='''give me current tech {numberOfTopic} intresting topics to  make my notes for my cloud exam..!''',
    validate_template=True,
    input_variables= ['numberOfTopic']
)

templateNotes = PromptTemplate(
    template=''' create notes for each given  topics {topics} for batter prepration for exam ''',
    validate_template=True,
    input_variables= ['topics']
)

parser = StrOutputParser()

chainTopics = RunnableSequence(templateGetTopics , model , parser)

chain = RunnableParallel({
    "Topics": RunnablePassthrough(),
    "Notes": RunnableSequence(templateNotes,model,parser)
})

finalChain =  RunnableSequence(chainTopics,chain)


print(finalChain.invoke({
    "numberOfTopic": 2
}))




# {
#   "Topics": "Here are two current cloud topics with note-ready points:\n\n## "
#   "1. Serverless Computing\n"
#   "**Definition:** A cloud model where the provider manages the servers, and you run code in response to events without provisioning or maintaining infrastructure.\n\n**Key points:**\n- **Function as a Service (FaaS):** Small functions run on triggers (e.g., AWS Lambda, Azure Functions, Google Cloud Functions)\n- **Pay-per-use billing:** You pay for execution time and requests, not idle capacity\n- **Auto-scaling:** Scales from zero to thousands of instances automatically\n- **Event-driven:** Triggered by HTTP requests, file uploads, database changes, message queues, etc.\n- **Stateless:** Functions normally don't keep state between runs; use external storage (databases, object storage)\n\n**Advantages:** Lower operational overhead, cost-efficient for variable workloads, faster time to market\n**Disadvantages:** Cold start latency, vendor lock-in, limited execution time, harder debugging and monitoring\n**Common use cases:** APIs, image/video processing, IoT data handling, scheduled tasks, chatbots\n\n---\n\n## 2. Multi-Cloud and Hybrid Cloud\n**Definition:**\n- **Multi-cloud:** Using services from two or more public cloud providers (e.g., AWS + Azure + GCP)\n- **Hybrid cloud:** Combining a private cloud or on-premises infrastructure with a public cloud, connected so data and applications can move between them\n\n**Key points:**\n- **Why organizations adopt it:** Avoid vendor lock-in, improve resilience and disaster recovery, meet data residency/compliance rules, use best-of-breed services, optimize cost\n- **Connectivity:** VPNs, dedicated links (e.g., AWS Direct Connect, Azure ExpressRoute), SD-WAN\n- **Management tools:** Kubernetes and containers for portability, Terraform for infrastructure as code, cloud management platforms (e.g., Azure Arc, Google Anthos)\n- **Challenges:** Complexity, inconsistent security policies, data egress costs, skills gap, interoperability issues\n\n**Exam tip:** Remember the difference. Multi-cloud = multiple public clouds. Hybrid = public + private/on-premises.\n\n---\n\nIf you tell me your exam (AWS, Azure, GCP, CompTIA Cloud+, etc.) or the syllabus, I can make these notes more targeted or suggest a different pair of topics.",
#   "Notes": "# Study Notes: Cloud Computing Topics\n\n---\n\n## Topic 1: Serverless Computing\n\n### Core Concept\n- **Definition:** The cloud provider manages the servers. You write code and the platform runs it in response to events.\n- **Key idea:** \"Serverless\" does not mean there are no servers. It means you don't provision, patch, or manage them.\n\n### Main Characteristics\n| Feature | What it means | Exam keyword |\n|---|---|---|\n| Function as a Service (FaaS) | Small, single-purpose functions | Functions |\n| Event-driven | Runs when a trigger fires | Triggers |\n| Pay-per-use | Billed for executions and compute time, not idle time | Billing |\n| Auto-scaling | Scales from zero to thousands of instances | Scale-to-zero |\n| Stateless | No state kept between invocations | External storage |\n\n### Common Triggers\n- HTTP requests (API Gateway)\n- File uploads (object storage events)\n- Database changes (streams)\n- Message queues (SQS, Pub/Sub)\n- Scheduled tasks (cron-style timers)\n\n### Major Platforms\n- **AWS Lambda**\n- **Azure Functions**\n- **Google Cloud Functions**\n\n### Advantages\n- Low operational overhead\n- Cost-efficient for variable or unpredictable workloads\n- Faster time to market\n- Built-in high availability and scaling\n\n### Disadvantages\n- **Cold start latency:** The first request after idle time is slower\n- **Vendor lock-in:** Triggers and APIs are platform-specific\n- **Execution limits:** For example, AWS Lambda has a 15-minute maximum runtime\n- **Harder debugging and monitoring:** Distributed and ephemeral execution\n- **Not ideal for long-running or high-steady-state workloads**, where VMs or containers can be cheaper\n\n### Common Use Cases\n- REST APIs and backends\n- Image and video processing\n- IoT data handling\n- Scheduled jobs and backups\n- Chatbots and notification systems\n\n### Exam Quick Recall\n- **Serverless ≠ no servers.** The provider manages them.\n- **Stateless functions** store data in databases or object storage.\n- **Cold start** is the main performance drawback.\n- **Scale to zero** means no cost when idle.\n\n---\n\n## Topic 2: Multi-Cloud and Hybrid Cloud\n\n### Core Definitions\n| Model | Meaning | Example |\n|---|---|---|\n| **Multi-cloud** | Two or more **public** cloud providers | AWS + Azure + GCP |\n| **Hybrid cloud** | **Public cloud + private cloud or on-premises** connected together | Private data center + AWS |\n\n**Memory trick:** *Multi = many public clouds. Hybrid = public + private.*\n\n### Why Organizations Adopt It\n- **Avoid vendor lock-in**\n- **Resilience and disaster recovery:** Failover across providers\n- **Compliance and data residency:** Keep data in specific regions or on-premises\n- **Best-of-breed services:** Use the best tool from each provider\n- **Cost optimization:** Choose the cheapest option per workload\n- **Legacy integration:** Keep existing systems on-premises\n\n### Connectivity Options\n- **Site-to-site VPN:** Encrypted tunnel over the internet, lower cost, lower bandwidth\n- **Dedicated links:** Private connections with more consistent performance\n  - AWS Direct Connect\n  - Azure ExpressRoute\n  - Google Cloud Interconnect\n- **SD-WAN:** Software-defined WAN that manages links intelligently\n\n### Management Tools\n- **Containers and Kubernetes:** Portability across environments\n- **Terraform:** Infrastructure as code that works across providers\n- **Cloud management platforms:**\n  - Azure Arc\n  - Google Distributed Cloud (formerly Anthos)\n\n### Challenges\n- **Complexity** in operations and architecture\n- **Inconsistent security policies** across environments\n- **Data egress costs** when moving data out of a cloud\n- **Skills gap:** Staff must know multiple platforms\n- **Interoperability issues** between APIs and services\n\n### Multi-Cloud vs. Hybrid Cloud at a Glance\n| Aspect | Multi-Cloud | Hybrid Cloud |\n|---|---|---|\n| Environments | Multiple public clouds | Public + private/on-premises |\n| Main goal | Flexibility, avoid lock-in | Keep control over sensitive data, extend infrastructure |\n| Connectivity | Often internet or inter-cloud links | VPN or dedicated links to on-premises |\n| Typical tool | Terraform, Kubernetes | Azure Arc, Anthos/Distributed Cloud, VMware |\n\n### Exam Quick Recall\n- Multi-cloud uses **only public clouds**.\n- Hybrid cloud **includes on-premises or private infrastructure**.\n- Kubernetes and Terraform are the usual answers for **portability** and **consistency**.\n- Data egress fees are a common **hidden cost** trap.\n\n---\n\n## Practice Questions\n\n1. Which serverless feature means no charges when a function is idle?\n   **Answer:** Pay-per-use billing (scale to zero).\n\n2. A company keeps customer data on-premises for compliance and uses AWS for web hosting. What model is this?\n   **Answer:** Hybrid cloud.\n\n3. What is the main performance drawback of serverless functions?\n   **Answer:** Cold start latency.\n\n4. Which two services connect on-premises networks to a public cloud through dedicated links?\n   **Answer:** AWS Direct Connect and Azure ExpressRoute (Google Cloud Interconnect is also correct).\n\n5. An organization uses AWS, Azure, and GCP for different workloads to reduce dependence on one vendor. What is this model called?\n   **Answer:** Multi-cloud.\n\n---\n\n**Study tip:** Write each definition from memory, then compare it with the notes. Practice the 5 questions above without looking at the answers. If you tell me your exam (AWS Cloud Practitioner, Azure AZ-900, GCP, CompTIA Cloud+, etc.), I can adjust these notes to match its exam objectives and add more practice questions."
# }
