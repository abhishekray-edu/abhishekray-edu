<p>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" width="880" alt="I build the systems that put AI agents to work. Abhishek Ray, software engineer at the Institute for Advanced Analytics and Society.">
</picture>
</p>

AI agents can write a research report in minutes. The hard part is proving that every claim in it came from a real source, and keeping the run alive when a server restarts halfway through. That's what I work on, as a software engineer at the Institute for Advanced Analytics and Society (IAAS), The University of Southern Mississippi.

[abhishekray.com.np](https://abhishekray.com.np) &nbsp;·&nbsp; [LinkedIn](https://www.linkedin.com/in/abhishekray100) &nbsp;·&nbsp; [abhishekray.edu@gmail.com](mailto:abhishekray.edu@gmail.com)

### Now: Enterprise Data Toolkit, for NOAA

EDT is a research platform that shows NOAA how its data products get used. An analyst asks a question. An LLM agent researches it inside an isolated cloud sandbox, using a 68,000-document NOAA corpus and live data tools, and the platform checks the cited report before it is published. I've been the top committer on our main branch since February. The repo is private, so here is my part in short:

- Built the checker that makes sure every claim in an AI-written report points to a real source and an exact quote, using fixed rules first and then an LLM judge.
- Made long AI report runs survive server restarts and closed browser tabs by moving them onto Temporal workflows. Streaming also cut the data refresh's peak memory from 810 MiB to 169 MiB.
- Rebuilt how the web app talks to AI agents in cloud sandboxes, and wrote most of the current code in the Go service that runs those sandboxes (ConnectRPC, MongoDB leader election with fencing tokens, safe retries, OpenTelemetry). The new design replaced about 14,000 lines of old relay code.
- Fixed 23 security findings, from injection to prompt-injection attacks on our agents, each with a regression test.
- Moved our parallel researcher agents (up to four per report) onto the new agent transport. Built a MongoDB-backed rate limiter so every instance shares one 1 request/second API quota, and hot-reload for agent skills, so a change no longer means rebuilding the sandbox image.
- Built hybrid semantic search (Atlas Vector Search plus cross-encoder reranking), and put Terraform behind GitHub Actions with keyless OIDC and an approval gate.

### Projects

**[Enclave](https://github.com/abhishekray-edu/enclave)** &nbsp;<sub>open source</sub><br>
A Chrome side-panel extension that runs LLMs on your own GPU, so nothing you read or ask leaves your machine. It answers questions about the page you're on, summarizes it, reads images and talks back.<br>
<sub>WebLLM on WebGPU · on-device RAG with ONNX Runtime Web · voice in and out &nbsp;|&nbsp; [Chrome Web Store](https://chromewebstore.google.com/detail/efhckfeohnnbgpfkbooemfpnfjpeojlo) · [source](https://github.com/abhishekray-edu/enclave)</sub>

**[TraceBright](https://tracebright.app)** &nbsp;<sub>Mississippi AI Innovation Hub</sub><br>
Drafts Program Integrity audit procedures for the Mississippi Department of Rehabilitation Services in about two minutes, with every step citing the rule behind it. Code, not the model, checks each quote word for word against stored source text. I'm the primary developer, working with Abhiyan Poudel.<br>
<sub>Strands Agents · Amazon Bedrock AgentCore · AWS Lambda &nbsp;|&nbsp; [tracebright.app](https://tracebright.app)</sub>
<!-- After Dec 4, when the Hub repo is public, append to the line above: · [source](https://github.com/MSITS-AI-Innovation-Hub/TraceBright) -->

**Life OS** &nbsp;<sub>private</sub><br>
My own to-do system, run by Claude and Codex agents that do real work on websites and in code. Nothing irreversible happens without a single-use permit, my approval on my phone and an entry in an append-only ledger.<br>
<sub>approval gate enforced in code · gws-guard safety hook · one approved pull request per code task · learns repeated web tasks</sub>

**SnakeSplit AI** &nbsp;<sub>private</sub><br>
Snap a receipt and it splits the bill. It reads every line item, guesses who shared what from your group's past splits and keeps a ledger of who owes whom. I built it alone and rebuilt it four times in two months.<br>
<sub>React · TypeScript · FastAPI · Supabase</sub>

**Skim** &nbsp;<sub>private</sub><br>
Turns a lecture video into a study note with timestamp links back into the video and spaced-repetition review. Long lectures are split on topic boundaries and parallel agents write the sections.<br>
<sub>Python · spaced repetition · parallel agents</sub>

### Tools I use most

Go, TypeScript and Python. Temporal for long-running work, MongoDB with Atlas Vector Search, MCP tool servers, Daytona sandboxes, and AWS with Terraform and GitHub Actions.

### Also

I study computer science at Southern Miss and lead our AWS Student Builder Group.

If you're hiring for AI infrastructure or backend roles, [email me](mailto:abhishekray.edu@gmail.com).
