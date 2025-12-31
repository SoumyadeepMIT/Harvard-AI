import torch
from pomegranate.distributions import Categorical, ConditionalCategorical
from pomegranate.markov_chain import MarkovChain

# Define starting probabilities
# Using torch tensors with shape (1, 2) for [sun, rain]
probs_start = torch.tensor([[0.5, 0.5]])
start = Categorical(probs=probs_start)

# Define transition model
# Shape (2, 2): 2 states x 2 possible outcomes
# First row: from sun -> [sun, rain]
# Second row: from rain -> [sun, rain]
probs_transitions = torch.tensor([
    [0.8, 0.2],  # sun -> sun (0.8), rain (0.2)
    [0.3, 0.7]   # rain -> sun (0.3), rain (0.7)
])
transitions = ConditionalCategorical(probs=[probs_transitions])

# Create Markov chain
model = MarkovChain([start, transitions])

# Sample 50 states from chain
samples = model.sample(50)          # (50, 2, 1)
main_chain = samples[:, 0, :]       # (50, 1)
main_chain = main_chain.squeeze(-1) # (50,)

state_names = ["sun", "rain"]
samples_named = [state_names[int(s)] for s in main_chain]
print(samples_named)