# AI Cost Guardian

Gatekeeper for AI API spend, with incident memory in Vectorize Hindsight and analysis by Groq.

## Run (Python 3.12+)
    python -m venv .venv
    .venv\Scripts\activate        (Mac/Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    copy .env.example .env        (then add your keys)
    python test_hindsight.py
    streamlit run app.py

## Demo script
1. Normal traffic: requests are allowed.
2. Runaway loop: the gatekeeper blocks repeated steps.
3. Investigate and fix: Analyze with memory, then Verify Fix.
4. Reset demo, then run the loop again and analyze: the earlier incident is recalled.
5. Bad deploy, then Budget burst: flag, downgrade, block.

## Files
simulator.py (fake requests), gatekeeper.py (rules), memory.py (Hindsight), app.py (dashboard).
Costs and traffic are simulated.
