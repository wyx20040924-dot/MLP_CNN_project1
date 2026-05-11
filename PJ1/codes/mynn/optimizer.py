from abc import abstractmethod
import numpy as np


class Optimizer:
    def __init__(self, init_lr, model) -> None:
        self.lr = init_lr
        self.model = model

    @abstractmethod
    def step(self):
        pass


class SGD(Optimizer):
    def __init__(self, init_lr, model):
        super().__init__(init_lr, model)
    
    def step(self):
        for layer in self.model.layers:
            if layer.optimizable:
                for key in layer.params.keys():
                    if layer.weight_decay:
                        layer.params[key] *= (1 - self.lr * layer.weight_decay_lambda)
                    
                    layer.params[key] -= self.lr * layer.grads[key]

class MomentGD(Optimizer):
    def __init__(self, init_lr, model, mu=0.9):
        super().__init__(init_lr, model)
        self.mu = mu
        self.velocities = {}  # Store velocity for each parameter
    
    def step(self):
        for layer_idx, layer in enumerate(self.model.layers):
            if layer.optimizable:
                for key in layer.params.keys():
                    # Initialize velocity if not exists
                    if (layer_idx, key) not in self.velocities:
                        self.velocities[(layer_idx, key)] = np.zeros_like(layer.params[key])
                    
                    # Apply weight decay if needed
                    if layer.weight_decay:
                        layer.params[key] *= (1 - self.lr * layer.weight_decay_lambda)
                    
                    # Update with momentum
                    self.velocities[(layer_idx, key)] = (self.mu * self.velocities[(layer_idx, key)] 
                                                          - self.lr * layer.grads[key])
                    layer.params[key] += self.velocities[(layer_idx, key)]