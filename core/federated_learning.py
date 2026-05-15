import numpy as np
from typing import List, Dict

class FederatedLearningNode:
    """
    Sovereign-IQ Federated Learning Orchestrator
    Simulates a local node training a global model without sharing raw data.
    """
    
    def __init__(self, node_id: str, local_data: np.ndarray):
        self.node_id = node_id
        self.local_data = local_data
        self.local_model_weights = np.random.randn(local_data.shape[1], 1)

    def train_local_step(self, global_weights: np.ndarray, learning_rate: float = 0.01) -> np.ndarray:
        """
        Trains the global model weights on local data and returns the update (gradient).
        Only gradients are sent to the aggregator, never raw data.
        """
        # Simple Linear Regression Gradient Descent simulation
        X = self.local_data
        y = np.dot(X, global_weights) + np.random.normal(0, 0.1, (X.shape[0], 1)) # Simulated labels
        
        predictions = np.dot(X, global_weights)
        error = predictions - y
        gradient = np.dot(X.T, error) / len(X)
        
        # Apply Differential Privacy: Add Laplacian noise to the gradient
        noise = np.random.laplace(0, 0.1, gradient.shape)
        privacy_preserving_gradient = gradient + noise
        
        return privacy_preserving_gradient

class FederatedAggregator:
    """
    The Marketplace Aggregator that coordinates training.
    """
    
    def __init__(self, input_dim: int):
        self.global_weights = np.random.randn(input_dim, 1)

    def aggregate_updates(self, updates: List[np.ndarray]):
        """
        Averages the gradients from all nodes (Federated Averaging).
        """
        avg_gradient = np.mean(updates, axis=0)
        self.global_weights -= avg_gradient # Update global model

# Simulation
if __name__ == "__main__":
    print("--- Sovereign-IQ Federated Learning Simulation ---")
    
    # 5 Users (Nodes) with local health data (10 features each)
    nodes = [FederatedLearningNode(f"user_{i}", np.random.randn(100, 10)) for i in range(5)]
    aggregator = FederatedAggregator(input_dim=10)
    
    for epoch in range(5):
        updates = []
        for node in nodes:
            update = node.train_local_step(aggregator.global_weights)
            updates.append(update)
        
        aggregator.aggregate_updates(updates)
        print(f"Epoch {epoch+1}: Global model weights updated via 5 nodes (Privacy-Preserved).")
    
    print("\nTraining Complete. Raw user data never left their local devices.")
