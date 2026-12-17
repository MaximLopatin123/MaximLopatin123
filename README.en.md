# Maxim Lopatin · AI Engineer

I build **IQCall**, a call analytics system that helps sales teams verify what was agreed with a customer. I work on speech recognition, local LLM inference and integrations with amoCRM.

[Telegram](https://t.me/Pezzonovanteeeq) · [Email](mailto:ml0061419@gmail.com) · [Русский](https://github.com/MaximLopatin123)

## IQCall

> **Example · 00:18**　“I’ll send the estimate by 4 pm on Friday.”

Did the sales rep actually commit to that deadline? I linked model findings to timestamped transcript segments so reviewers can play the relevant part of a call.

- **Speech and language models.** Integrated Whisper and GigaAM for transcription and Qwen via Ollama for structured call assessment.
- **Evidence checks.** If the model joins two statements under one citation, the validator asks for a correction. A second mismatch stops the analysis.
- **CRM integration.** Combined call records with deal history in amoCRM and scoped access by company and department.

[Python example](./evidence) · [Regression tests](./evidence/test_evidence.py) · [Architecture notes in Russian](./IQCall.md)

### Document assistant architecture

I designed a workflow for drafting proposals, meeting minutes and deal summaries. In this design, a local **Qwen** model retrieves terms from documents and transcripts on the company server. **ChatGPT** drafts the text using approved, de-identified facts. IQCall inserts customer details locally and links the draft to its sources. If a quoted price conflicts with a price list, the reviewer sees both amounts before approving the proposal.

**Stack**　Python · Flask · SQLAlchemy · SQLite · Ollama · JavaScript · Linux · Nginx · Gunicorn

## Selected web projects

| [Dom Lider ↗](https://maximlopatin123.github.io/domlider-demo/) | [Dekol Furniture ↗](https://maximlopatin123.github.io/dekol-mebel-demo/) |
| :--- | :--- |
| [![House project](./assets/dom-lider.jpg)](https://maximlopatin123.github.io/domlider-demo/) | [![Kitchen design](./assets/dekol.jpg)](https://maximlopatin123.github.io/dekol-mebel-demo/) |
| House plans and an interactive Three.js model. | A 68-item furniture catalog with galleries and category navigation. |
| [Live demo](https://maximlopatin123.github.io/domlider-demo/) · [Code](https://github.com/MaximLopatin123/domlider-demo) | [Live demo](https://maximlopatin123.github.io/dekol-mebel-demo/) · [Code](https://github.com/MaximLopatin123/dekol-mebel-demo) |
