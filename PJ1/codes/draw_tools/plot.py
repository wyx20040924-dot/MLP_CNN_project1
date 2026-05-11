# plot the score and loss
import matplotlib.pyplot as plt
import numpy as np

colors_set = {'Kraftime': ('#E3E37D', '#968A62')}

def plot(runner, axes, set=colors_set['Kraftime']):
    """
    绘制训练曲线
    runner: RunnerM 对象，需要有 train_loss, train_scores, dev_loss, dev_scores 属性
            建议同时有 train_iterations 和 dev_iterations 属性
    axes: matplotlib axes 对象，shape (2,)
    """
    train_color = set[0]
    dev_color = set[1]
    
    # 获取训练数据
    train_loss = runner.train_loss
    train_scores = runner.train_scores
    
    # 获取验证数据
    dev_loss = runner.dev_loss
    dev_scores = runner.dev_scores
    
    # 获取 x 轴坐标
    if hasattr(runner, 'train_iterations') and len(runner.train_iterations) == len(train_loss):
        train_x = runner.train_iterations
    else:
        train_x = list(range(len(train_loss)))
    
    if hasattr(runner, 'dev_iterations') and len(runner.dev_iterations) == len(dev_loss):
        dev_x = runner.dev_iterations
    else:
        # 如果没有记录，估算验证点的位置
        if len(train_loss) > 0 and len(dev_loss) > 0:
            eval_interval = len(train_loss) // len(dev_loss)
            dev_x = [i * eval_interval for i in range(len(dev_loss))]
        else:
            dev_x = []
    
    # 绘制训练损失变化曲线
    axes[0].plot(train_x, train_loss, color=train_color, label="Train loss")
    # 绘制评价损失变化曲线（只有当有验证损失数据时才绘制）
    if len(dev_loss) > 0 and len(dev_x) > 0:
        axes[0].plot(dev_x, dev_loss, color=dev_color, linestyle="--", label="Dev loss")
    axes[0].set_ylabel("loss")
    axes[0].set_xlabel("iteration")
    axes[0].set_title("")
    axes[0].legend(loc='upper right')
    
    # 绘制训练准确率变化曲线
    axes[1].plot(train_x, train_scores, color=train_color, label="Train accuracy")
    # 绘制评价准确率变化曲线
    if len(dev_scores) > 0 and len(dev_x) > 0:
        axes[1].plot(dev_x, dev_scores, color=dev_color, linestyle="--", label="Dev accuracy")
    axes[1].set_ylabel("score")
    axes[1].set_xlabel("iteration")
    axes[1].legend(loc='lower right')