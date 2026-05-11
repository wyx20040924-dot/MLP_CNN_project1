import numpy as np
import os
from tqdm import tqdm

class RunnerM():
    """
    This is an exmaple to train, evaluate, save, load the model. However, some of the function calling may not be correct 
    due to the different implementation of those models.
    """
    def __init__(self, model, optimizer, metric, loss_fn, batch_size=16, scheduler=None):
        self.model = model
        self.optimizer = optimizer
        self.loss_fn = loss_fn
        self.metric = metric
        self.scheduler = scheduler
        self.batch_size = batch_size

        self.train_scores = []
        self.dev_scores = []
        self.train_loss = []
        self.dev_loss = []
        self.dev_iterations = []  # 记录验证时的 iteration
        self.train_iterations = []  # 记录训练时的 iteration

    def train(self, train_set, dev_set, **kwargs):

        num_epochs = kwargs.get("num_epochs", 0)
        log_iters = kwargs.get("log_iters", 100)
        save_dir = kwargs.get("save_dir", "best_model")
        eval_interval = kwargs.get("eval_interval", 500)
        augment_type = kwargs.get("augment_type", None)  # 新增：数据增强类型
        augment_prob = kwargs.get("augment_prob", 0.5)   # 新增：增强概率

        if not os.path.exists(save_dir):
            os.mkdir(save_dir)

        best_score = 0
        total_iterations = 0

        for epoch in range(num_epochs):
            X, y = train_set

            assert X.shape[0] == y.shape[0]

            idx = np.random.permutation(range(X.shape[0]))

            X = X[idx]
            y = y[idx]

            num_samples = X.shape[0]
            num_batches = (num_samples + self.batch_size - 1) // self.batch_size  # 向上取整

            for iteration in range(num_batches):
                start_idx = iteration * self.batch_size
                end_idx = min(start_idx + self.batch_size, num_samples)
                
                train_X = X[start_idx:end_idx]
                train_y = y[start_idx:end_idx]
                
                # 跳过空batch（理论上不会发生，但安全检查）
                if len(train_X) == 0:
                    continue
                if augment_type is not None:
                    from mynn.data_augmentation import augment_batch
                    train_X, train_y = augment_batch(train_X, train_y, augment_type, augment_prob)

                logits = self.model(train_X)
                trn_loss = self.loss_fn(logits, train_y)
                self.train_loss.append(trn_loss)
                self.train_iterations.append(total_iterations)
                
                trn_score = self.metric(logits, train_y)
                self.train_scores.append(trn_score)

                self.loss_fn.backward()
                self.optimizer.step()
                
                if self.scheduler is not None:
                    self.scheduler.step()
                
                total_iterations += 1
                
                # 检查是否需要评估
                should_eval = (total_iterations % eval_interval == 0)
                should_log = (iteration % log_iters == 0)
                
                if should_eval:
                    dev_score, dev_loss = self.evaluate(dev_set)
                    self.dev_scores.append(dev_score)
                    self.dev_loss.append(dev_loss)
                    self.dev_iterations.append(total_iterations)
                    
                    # 无论是否 best，都输出 dev 结果
                    print(f"\n[Evaluation at iteration {total_iterations}]")
                    print(f"  [Dev] loss: {dev_loss:.4f}, score: {dev_score:.4f}")
                    
                    if dev_score > best_score:
                        save_path = os.path.join(save_dir, 'best_model.pickle')
                        self.save_model(save_path)
                        print(f"  🎉 Best accuracy updated: {best_score:.5f} --> {dev_score:.5f}")
                        best_score = dev_score
                    
                    # 也打印当前训练信息（如果到了 log_iters）
                    if should_log:
                        print(f"\n  [Train] loss: {trn_loss:.4f}, score: {trn_score:.4f}")
                        
                elif should_log:
                    # 只打印训练信息
                    print(f"epoch: {epoch}, iter: {iteration}/{num_batches}, total_iter: {total_iterations}")
                    print(f"  [Train] loss: {trn_loss:.4f}, score: {trn_score:.4f}")

        self.best_score = best_score
        print(f"\n{'='*50}")
        print(f"Training completed! Best validation accuracy: {best_score:.4f}")
        print(f"{'='*50}")

    def evaluate(self, data_set):
        X, y = data_set
        logits = self.model(X)
        loss = self.loss_fn(logits, y)
        score = self.metric(logits, y)
        return score, loss
    
    def save_model(self, save_path):
        self.model.save_model(save_path)