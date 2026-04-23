# Homework 4 - LLM Interaction Through Code

This repository is my submission for Homework 4 in AI 100.
For this assignment, I used Python to interact with a free open-source language model instead of using a web interface.

## What I used
- Python
- Hugging Face `transformers`
- `google/flan-t5-small` (free open-source model)

## What the script does
The script loads the model locally, sends it several different prompts, and prints the outputs.
I used a few prompt variations so I could compare how the model responded to different instructions.

## Prompt experiments
The script includes three prompt styles:
1. A basic explanation prompt
2. A version aimed at a 10-year-old
3. A prompt asking for practical student uses

## What I noticed
From these experiments, I noticed that the outputs change depending on the wording and audience of the prompt.
The simpler audience prompt produced a more basic explanation, while the student-use prompt gave a more concrete list.
This showed me that interacting with an LLM through code gives more control and makes it easier to test multiple inputs.

## Files
- `main.py` - Python script that runs the experiments
- `requirements.txt` - required packages

## How to run it
1. Install Python 3.10 or newer
2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the script:
   ```bash
   python main.py
   ```

## Assignment fit
This submission matches the homework because it uses code to interact with an LLM, experiments with multiple inputs, and inspects the outputs.
It does not rely on a commercial model or a web-based chat interface.
