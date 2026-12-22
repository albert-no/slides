# Albert's requests — verbatim

## C01 — Talk and requested output (2026-12-16)
I will be giving a talk at KRAFTON 20270108.
here are some rough overview of the talk. Can you give me the detailed slides-by-slides plan? (1-2 lines per slides).

## C02 — Opening progression
Alignment
LLM: refuse on harmful prompt
LRM: now the model can think
agent: now the model have access to world, and can do actions
multiagent: now the agent can interact and influence each other.
Huggingface incident.

## C03 — Where alignment happens
where does the model alignment is hapenning? (check the literature). DPO, human feedback, preference learning, mid training.

## C04 — Shallow alignment
how fragile the alignment is
SAFETY ALIGNMENT SHOULD BE MADE MORE THAN JUST A FEW TOKENS DEEP
openreview.net/pdf?…
ICLR 2025 outstanding paper award

## C05 — SafePath and portraits
SAFEPATH: Preventing Harmful Reasoning in Chain-of-Thought via Early Alignment
openreview.net/pdf?…
NeurIPS 2025
add pictures of authors (sangyeon and wonje)
wonjejeung.github.io
ai-isl.yonsei.ac.kr/team.html

## C06 — Benign DPO and portrait
Few-Shot Truly Benign DPO Attack for Jailbreaking LLMs
openreview.net/pdf?…
NeurIPS 2026
add pictures of authors (wonje)
wonjejeung.github.io

## C07 — Chain-of-thought monitoring
Other literatures
cot is unreliable (summarize alignment.anthropic.com/reports/active-concealment-of-information)

## C08 — Activation steering
activation steering (find the literature). safety vector and steering
it is like binary classifier

## C09 — Training transfer
Subliminal Learning
distillation with codes
Emergent misalignment
finetune with insecure code
in RSI era (or previous model provides training data for next generation, or previous model trains the next model, etc), this is important

## C10 — Closing position
Alien mind
openai.com/ko-KR/index/an-alien-mind
I do no think AI has conciousness, I do not support AI right (or even meaningful)
but I think the training framework/environment matters in model’s robust alignment.

## C11 — Supplied source URLs
[link: https://openreview.net/pdf?id=6Mxhg9PtDE]
[link: https://openreview.net/pdf?id=vIaNnnQxcl]
[link: https://wonjejeung.github.io/]
[link: https://ai-isl.yonsei.ac.kr/team.html]
[link: https://openreview.net/pdf?id=YYktVzBliW]
[link: https://alignment.anthropic.com/reports/active-concealment-of-information/]
[link: https://openai.com/ko-KR/index/an-alien-mind/]

## C12 — Duration, audience and incident clarification (2026-12-16)
roughly 45 mins
LLM experts at KRAFTON but probably not super familar with LLM alignment.
OpenAI huggingface incident.  (check 261202 yonsei future talk)

## C13 — Prioritize our work and check POSTECH (2026-12-19)
I want to focus more on our own work SAFEPATH and NeurIPS benign DPO. the extension and recent works can be shorten a bit. you may want to check talks/postech260821 as well

## C14 — Build approval; restore optional literature slides (2026-12-19)
okay. start working on the slides. but i think you can add back “activation steering, competing midtraining studies, and recent mechanism” with additional slides as well. I will decide later whether keep them or remove

## C15 — Integrity over duration (2026-12-19)
do not mind 45-min talk. it can be longer cause I will trim it later anyways. focus more on integrity
