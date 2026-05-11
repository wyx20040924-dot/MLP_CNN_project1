from abc import abstractmethod
import numpy as np

class Layer():
    def __init__(self) -> None:
        self.optimizable = True
    
    @abstractmethod
    def forward():
        pass

    @abstractmethod
    def backward():
        pass


class Linear(Layer):
    """
    The linear layer for a neural network. You need to implement the forward function and the backward function.
    """
    def __init__(self, in_dim, out_dim, initialize_method=np.random.normal, weight_decay=False, weight_decay_lambda=1e-8) -> None:
        super().__init__()
        self.params = {
            'W': np.random.randn(in_dim, out_dim) * 0.01,
            'b': np.zeros((1, out_dim))
        }
        self.grads = {'W' : None, 'b' : None}
        self.input = None # Record the input for backward process.a

        self.weight_decay = weight_decay # whether using weight decay
        self.weight_decay_lambda = weight_decay_lambda # control the intensity of weight decay
            
    
    def __call__(self, X) -> np.ndarray:
        return self.forward(X)

    def forward(self, X):
        """
        input: [batch_size, in_dim]
        out: [batch_size, out_dim]
        """
        self.input = X  # 保存输入，backward要用
        output = X @ self.params['W'] + self.params['b']
        return output

    def backward(self, grad : np.ndarray):
        """
        input: [batch_size, out_dim] the grad passed by the next layer.
        output: [batch_size, in_dim] the grad to be passed to the previous layer.
        This function also calculates the grads for W and b.
        """
        X = self.input

        # 梯度计算
        dW = X.T @ grad
        db = np.sum(grad, axis=0, keepdims=True)
        dX = grad @ self.params['W'].T

        # weight decay（如果有）
        if self.weight_decay:
            dW += self.weight_decay_lambda * self.params['W']

        # 保存梯度
        self.grads['W'] = dW
        self.grads['b'] = db

        return dX
    
    def clear_grad(self):
        self.grads = {'W' : None, 'b' : None}

class conv2D(Layer):
    """
    使用简单循环实现的卷积层（便于理解和调试）
    """
    def __init__(self, in_channels, out_channels, kernel_size, stride=1, padding=0,
                 initialize_method=np.random.normal, weight_decay=False, weight_decay_lambda=1e-8):
        super().__init__()
        
        self.in_channels = in_channels
        self.out_channels = out_channels
        self.kernel_size = kernel_size if isinstance(kernel_size, tuple) else (kernel_size, kernel_size)
        self.stride = stride
        self.padding = padding
        
        # 初始化权重和偏置
        scale = np.sqrt(2.0 / (in_channels * kernel_size * kernel_size))
        self.params = {
            'W': np.random.randn(out_channels, in_channels, self.kernel_size[0], self.kernel_size[1]) * scale,
            'b': np.zeros(out_channels)
        }
        
        self.grads = {'W': None, 'b': None}
        self.input = None
        self.input_padded = None
        
        self.weight_decay = weight_decay
        self.weight_decay_lambda = weight_decay_lambda
    
    def __call__(self, X):
        return self.forward(X)
    
    def forward(self, X):
        """
        X: [batch_size, in_channels, height, width]
        返回: [batch_size, out_channels, out_h, out_w]
        """
        self.input = X
        N, C, H, W = X.shape
        k_h, k_w = self.kernel_size
        stride = self.stride
        padding = self.padding
        
        # 添加padding
        if padding > 0:
            self.input_padded = np.pad(X, ((0, 0), (0, 0), (padding, padding), (padding, padding)), mode='constant')
        else:
            self.input_padded = X
        
        H_padded = H + 2 * padding
        W_padded = W + 2 * padding
        
        # 计算输出尺寸
        out_h = (H_padded - k_h) // stride + 1
        out_w = (W_padded - k_w) // stride + 1
        
        # 初始化输出
        out = np.zeros((N, self.out_channels, out_h, out_w))
        
        # 执行卷积
        for n in range(N):
            for oc in range(self.out_channels):
                for i in range(out_h):
                    for j in range(out_w):
                        # 计算卷积窗口的起始位置
                        i_start = i * stride
                        i_end = i_start + k_h
                        j_start = j * stride
                        j_end = j_start + k_w
                        
                        # 提取窗口 [C, k_h, k_w]
                        window = self.input_padded[n, :, i_start:i_end, j_start:j_end]
                        
                        # 卷积操作
                        out[n, oc, i, j] = np.sum(window * self.params['W'][oc]) + self.params['b'][oc]
        
        return out
    
    def backward(self, dout):
        """
        dout: [batch_size, out_channels, out_h, out_w]
        返回: dX [batch_size, in_channels, height, width]
        """
        N, C, H, W = self.input.shape
        k_h, k_w = self.kernel_size
        stride = self.stride
        padding = self.padding
        
        H_padded = H + 2 * padding
        W_padded = W + 2 * padding
        out_h = dout.shape[2]
        out_w = dout.shape[3]
        
        # 初始化梯度
        dX_padded = np.zeros((N, C, H_padded, W_padded))
        dW = np.zeros_like(self.params['W'])
        db = np.zeros_like(self.params['b'])
        
        # 计算梯度
        for n in range(N):
            for oc in range(self.out_channels):
                for i in range(out_h):
                    for j in range(out_w):
                        i_start = i * stride
                        i_end = i_start + k_h
                        j_start = j * stride
                        j_end = j_start + k_w
                        
                        # 提取窗口
                        window = self.input_padded[n, :, i_start:i_end, j_start:j_end]
                        
                        # dW 梯度
                        dW[oc] += dout[n, oc, i, j] * window
                        
                        # db 梯度
                        db[oc] += dout[n, oc, i, j]
                        
                        # dX 梯度
                        dX_padded[n, :, i_start:i_end, j_start:j_end] += dout[n, oc, i, j] * self.params['W'][oc]
        
        # 移除 padding
        if padding > 0:
            dX = dX_padded[:, :, padding:-padding, padding:-padding]
        else:
            dX = dX_padded
        
        # 应用 weight decay
        if self.weight_decay:
            dW += self.weight_decay_lambda * self.params['W']
        
        # 保存梯度
        self.grads['W'] = dW
        self.grads['b'] = db
        
        return dX



class ReLU(Layer):
    """
    An activation layer.
    """
    def __init__(self) -> None:
        super().__init__()
        self.input = None

        self.optimizable =False

    def __call__(self, X):
        return self.forward(X)

    def forward(self, X):
        self.input = X
        output = np.where(X<0, 0, X)
        return output
    
    def backward(self, grads):
        assert self.input.shape == grads.shape
        output = np.where(self.input < 0, 0, grads)
        return output

class MultiCrossEntropyLoss(Layer):
    """
    A multi-cross-entropy loss layer, with Softmax layer in it, which could be cancelled by method cancel_softmax
    """
    def __init__(self, model = None, max_classes = 10) -> None:
        self.model = model
        self.max_classes = max_classes
        self.labels = None
        self.probs = None
        self.grads = None
        self.has_softmax = True

    def __call__(self, predicts, labels):
        return self.forward(predicts, labels)
    
    def forward(self, predicts, labels):
        """
        predicts: [batch_size, D]
        labels : [batch_size, ]
        This function generates the loss.
        """
        # / ---- your codes here ----/
        self.labels = labels

        # softmax
        probs = softmax(predicts)
        self.probs = probs

        # cross entropy
        batch_size = predicts.shape[0]
        log_likelihood = -np.log(probs[np.arange(batch_size), labels] + 1e-12)
        loss = np.mean(log_likelihood)

        return loss
    
    def backward(self):
        # first compute the grads from the loss to the input
        # / ---- your codes here ----/
        batch_size = self.probs.shape[0]

        grads = self.probs.copy()
        grads[np.arange(batch_size), self.labels] -= 1
        grads /= batch_size

        self.grads = grads
        # Then send the grads to model for back propagation
        self.model.backward(self.grads)

    def cancel_soft_max(self):
        self.has_softmax = False
        return self
    
class L2Regularization(Layer):
    """
    L2 Reg can act as weight decay that can be implemented in class Linear.
    """
    pass
       
def softmax(X):
    x_max = np.max(X, axis=1, keepdims=True)
    x_exp = np.exp(X - x_max)
    partition = np.sum(x_exp, axis=1, keepdims=True)
    return x_exp / partition