# Section D note

1. The AI's first version only matched IDs written with `#`, so "what about 102?" got no lookup.
2. An unknown ID sent the status "None" to the model, which invited a made-up answer; it now sends "order not found" and the prompt forbids guessing.
3. "Quit" with a capital or a trailing space did not exit; the input is now trimmed and lower-cased.

Testing with the real model also showed that the follow-up "And the one before that?" was answered "not found"; the prompt now tells the model to use earlier turns.

The testing and fixes were also done by AI, with the teacher's permission.
