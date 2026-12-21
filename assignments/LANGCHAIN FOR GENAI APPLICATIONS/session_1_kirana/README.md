# Session 1 - Introduction to LangChain: Why & What

## Tasks
1. `kirana_direct_call.py`: call the model directly (Gemini free tier or Ollama 1-4B) at temperature 0. Hand-build each prompt with an f-string for 5 fictional kirana products (name, price_inr, pack size), ask for a 20-word shelf description, save every prompt and reply to `direct_outputs.txt`. Read the API key from an environment variable.
2. `kirana_chain.ipynb`: install `langchain` plus the provider package. Build a prompt template (product_name, price_inr, pack_size, tone), fill it for the 5 products in Friendly and Formal tones, save the 10 formatted prompts to `prompt_preview.txt`. Do not call the model.
3. Join prompt template + model (temp 0) + string output parser with `|`. Run 5 products Friendly, then Formal by changing only inputs. Save inputs and outputs to `chain_outputs.txt`.
4. Extend into a two-step chain: description (max 20 words) then a 3-line shelf label. Run on 8 products (5 + 3 new), save `kirana_labels.csv` (product_name, description, shelf_label, description_word_count), print how many of 8 stayed within 20 words. Restart & Run All, then commit. Never commit the API key.

## Files to produce
- [x] `kirana_direct_call.py` (written; run it to generate `direct_outputs.txt`)
- [ ] `direct_outputs.txt`
- [x] `kirana_chain.ipynb` (task 2 done; tasks 3-4 will extend it)
- [x] `prompt_preview.txt`
- [ ] `chain_outputs.txt` (notebook cells written; run with your key to generate)
- [ ] `kirana_labels.csv` (notebook cells written; run with your key to generate)
