# Research: what makes an AI support agent safe in payments

This note sets the ground for the support agent project. It covers what a regulator has said about chatbots in finance, what OWASP and NIST say about the main technical risks, and what vendors suggest for testing. Every claim links to the page I read. Pages were read through a summarising fetch tool, except the NIST profile, which I read as extracted text.

## What the CFPB found about chatbots in finance

The CFPB's [Chatbots in consumer finance](https://www.consumerfinance.gov/data-research/research-reports/chatbots-in-consumer-finance/chatbots-in-consumer-finance/) (June 2023) names these problems:

- Wrong information. Language-model bots can give inaccurate or invented answers, and where the information is legally required to be accurate, an error can itself break the law.
- Failure to recognise disputes. Rule-based bots may register a dispute only when the customer uses specific wording, and may just repeat the disputed information.
- Doom loops. Customers get stuck in repetitive answers when the issue is outside the bot's scope.
- No path to a person. Bots can block access to live representatives.
- Privacy and security. Chat logs hold sensitive data, and impersonation bots can be used for phishing.

The report says institutions must comply with consumer financial law whatever the technology, and may be liable if a chatbot does not. A footnote says the report imposes no obligations and is not an interpretation of any law. I found no newer CFPB statement on chatbots.

The report cites survey figures from third parties, such as 80% of respondents feeling more frustrated, with no original source identified. I do not use them. I could not verify any official statistic on chatbot failure rates in finance.

## Technical risks and mitigations

OWASP's 2025 list for language-model applications covers three risks that matter here:

- [Prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): inputs, direct or hidden in external content, change the model's behaviour. OWASP says retrieval and fine-tuning do not fully prevent it. Its mitigations include constraining the model's role, validating outputs with deterministic code, filtering inputs and outputs, least privilege, human approval for high-risk actions, and regular adversarial testing that treats the model as an untrusted user.
- [Sensitive information disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/): outputs expose personal or financial data. OWASP warns that restrictions written into a system prompt can be bypassed by injection.
- [Excessive agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/): the system takes harmful actions because it has too many functions or too much autonomy. Mitigations include narrow tools, minimum permissions, and enforcing authorisation in downstream systems rather than in the model.

The NIST [Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) (July 2024) lists confabulation, data privacy and information integrity among its risks, and notes that over-reliance on model output can make confabulation worse. Its testing actions include evaluating capability claims with validated methods, avoiding conclusions from narrow or anecdotal assessments, verifying sources and citations in outputs, and checking that retrieval data is grounded. I read only part of its Measure section and not its red-teaming actions.

## What vendors say about testing

- Anthropic's [guide to test cases](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) says to mirror real usage, include edge cases such as irrelevant, harmful and ambiguous input, tag the edge cases, and prefer many automatically graded questions over a few human-graded ones.
- Anthropic's [page on reducing hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) suggests letting the model say it does not know, requiring citations and restricting answers to the provided documents. It says these techniques reduce hallucinations but do not eliminate them.
- Microsoft's [RAG evaluators](https://learn.microsoft.com/en-us/azure/ai-foundry/concepts/evaluation-evaluators/rag-evaluators) define groundedness as using no content outside the supplied context, and measure retrieval against labelled ground truth.
- OpenAI's [evals guide](https://developers.openai.com/api/docs/guides/evals) describes a labelled dataset scored by graders. It also says its Evals platform shuts down on 30 November 2026, so I use the method only and build nothing on the platform.

None of the vendor pages I read gives a recipe for refusal and escalation tests. This project designs its own, based on the CFPB failure modes and OWASP's adversarial testing advice.

## What this means for the project

1. Escalation to a person is a core feature, not a fallback. The CFPB names its absence as a harm.
2. A bot that only recognises keywords will miss real disputes. The evaluation should include paraphrases with no obvious keyword.
3. Answers should come only from a known knowledge base and cite the source.
4. Prompt-injection and data-request cases belong in the test set from the start.
5. The result of a small test set is a rough guide, so the write-up should show counts, not just percentages.
