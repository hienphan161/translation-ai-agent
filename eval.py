from langsmith import Client

from agent import agent, call_agent

# Initialize a client
client = Client()
dataset_name = "translate-ai-agent-test-dataset"

# Define an evaluator
def evaluate_correctness(inputs: dict, outputs: dict, reference_outputs: dict) -> bool:
    correct_count = 0   
    incorrect_count = 0
    for key, value in outputs.items():
        if value != reference_outputs["output"][key]:
            incorrect_count += 1
        else:
            correct_count += 1
    return correct_count / (correct_count + incorrect_count)

# Run the evaluation
results = client.evaluate(
    call_agent,
    data=dataset_name,
    evaluators=[evaluate_correctness],
    experiment_prefix="gpt-4o, baseline",  # optional, experiment name prefix
    description="Testing the baseline system.",  # optional, experiment description
    max_concurrency=4, # optional, add concurrency
)
