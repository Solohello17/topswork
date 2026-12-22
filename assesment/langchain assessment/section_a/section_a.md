# Section A: Concept Application

## S1. Pickle vs Joblib
Both serialise a fitted scikit-learn model. Pickle is built into Python, while Joblib stores large NumPy arrays more efficiently and supports compression.
I would use Joblib and load the model once when the Flask service starts, so hundreds of requests per hour reuse it.
Both can run arbitrary code on load, so only trusted files should be opened.
Both can also fail or silently behave differently if Python, scikit-learn or NumPy versions differ, so pin versions and test predictions after loading.

## S2. VAE vs Stable Diffusion
A VAE encodes an image into a small latent distribution and decodes a sample in one pass; it is fast but its images are often blurry.
Stable Diffusion starts from noise in a latent space and removes it step by step with a U-Net guided by a text encoder; it also uses a VAE to decode the result.
It gives much sharper, more realistic images and accepts both the description and a reference photo (image-to-image), though it is slower and needs a GPU.
For marketing I would choose Stable Diffusion, with human review so the picture does not misrepresent the real dish.

## S3. Decoder-only vs encoder-only
A GPT-style decoder-only model suits open questions: it uses masked (left-to-right) self-attention and generates fluent text one token at a time.
A BERT-style encoder-only model suits review classification: self-attention reads both directions, so each word is understood with its full context.
Fine-tuned with a small classification head, BERT outputs Positive, Neutral or Negative cheaply and consistently.
"Trending near me this weekend" also needs live data, so the GPT model should be given it through retrieval or a tool.

## S4. Zero-shot vs few-shot
Zero-shot gives only the instruction; few-shot also includes worked examples that show the expected tone and format.
With 3 annotated pairs per category I would use few-shot.
The prompt would set the role and policy rules, then give the category, its 3 complaint-response pairs, and the new complaint in the same layout.
It should ask for an apology, one concrete next step and no invented refunds, and escalate to a human when the complaint fits no category.

## S5. Agent vs simple chain
A simple chain follows a fixed path: build the prompt, call the model once, return the text.
An agent lets the model decide which tools to call, read their results and decide the next step.
Live availability, delivery time APIs and discount checks need real data and actions, so an agent is more appropriate.
Risks: it may pick the wrong tool or wrong arguments, and repeated calls raise cost and latency; limit iterations and validate every tool input.
Discount codes must still be verified by backend code, not by the model's judgement.

## S6. Fine-tuning vs RAG
Fine-tuning bakes knowledge into the weights, so a daily menu change means costly retraining, and the model can still state outdated facts confidently.
RAG indexes the 500-page policy and menu and retrieves relevant passages per question; updating means re-indexing only what changed, which is far cheaper.
Grounding with citations lowers hallucination, and private data stays in a store with access control, although retrieved text is still sent to the model provider.
I recommend RAG. Limits: poor chunking or retrieval gives wrong answers, the model can misread context, and each query adds latency and token cost.
