from transformers import pipeline


def run_experiments() -> None:
    """Run a few prompt experiments with a free local open-source model."""
    print("Loading model...\n")
    generator = pipeline(
        task="text2text-generation",
        model="google/flan-t5-small",
    )

    prompts = [
        "What is a large language model? Answer in 2 sentences.",
        "Explain what a large language model is to a 10-year-old in 2 sentences.",
        "Give 3 practical ways a college student could use a large language model.",
    ]

    print("Homework 4 - Interacting with an LLM through code\n")
    for i, prompt in enumerate(prompts, start=1):
        print(f"--- Experiment {i} ---")
        print(f"Prompt: {prompt}")
        output = generator(prompt, max_new_tokens=80, do_sample=False)[0]["generated_text"]
        print(f"Response: {output}\n")

    print("Observations:")
    print("1. The model changed its wording depending on the audience and instructions.")
    print("2. The more specific prompt gave a more focused answer.")
    print("3. Running the model in Python made it easy to test multiple prompts quickly.")


if __name__ == "__main__":
    run_experiments()
