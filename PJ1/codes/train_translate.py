# train_translate.py - 仅平移增强实验
import mynn as nn
from mynn.data_augmentation import create_augmented_dataset
from draw_tools.plot import plot

import numpy as np
from struct import unpack
import gzip
import matplotlib.pyplot as plt
import pickle

# fixed seed for experiment
np.random.seed(309)

# 加载数据
train_images_path = r'.\dataset\MNIST\train-images-idx3-ubyte.gz'
train_labels_path = r'.\dataset\MNIST\train-labels-idx1-ubyte.gz'

with gzip.open(train_images_path, 'rb') as f:
    magic, num, rows, cols = unpack('>4I', f.read(16))
    train_imgs = np.frombuffer(f.read(), dtype=np.uint8).reshape(num, 28*28)

with gzip.open(train_labels_path, 'rb') as f:
    magic, num = unpack('>2I', f.read(8))
    train_labs = np.frombuffer(f.read(), dtype=np.uint8)

# 划分训练集和验证集
idx = np.random.permutation(np.arange(num))
with open('idx.pickle', 'wb') as f:
    pickle.dump(idx, f)

train_imgs = train_imgs[idx]
train_labs = train_labs[idx]
valid_imgs = train_imgs[:10000]
valid_labs = train_labs[:10000]
train_imgs = train_imgs[10000:]
train_labs = train_labs[10000:]

# 归一化
train_imgs = train_imgs / train_imgs.max()
valid_imgs = valid_imgs / valid_imgs.max()

# 创建增强数据集（每个原始样本生成1个增强样本，总共约10万训练样本）
print("Creating augmented dataset with translation...")
train_imgs_aug, train_labs_aug = create_augmented_dataset(
    train_imgs, train_labs, 
    augment_type='translate',  # 仅平移
    augment_ratio=1.0          # 每个样本生成1个增强版本
)
print(f"Original training samples: {len(train_imgs)}")
print(f"Augmented training samples: {len(train_imgs_aug)}")

# 训练模型
linear_model = nn.models.Model_CNN()
optimizer = nn.optimizer.SGD(init_lr=0.005, model=linear_model)
scheduler = nn.lr_scheduler.MultiStepLR(optimizer=optimizer, milestones=[3125, 6250, 9375, 12500], gamma=0.5)
loss_fn = nn.op.MultiCrossEntropyLoss(model=linear_model, max_classes=train_labs.max()+1)

runner = nn.runner.RunnerM(linear_model, optimizer, nn.metric.accuracy, loss_fn, scheduler=scheduler)

runner.train([train_imgs_aug, train_labs_aug], [valid_imgs, valid_labs], 
             num_epochs=5, 
             log_iters=100, 
             eval_interval=500,
             save_dir=r'./best_models_translate')

# 绘图
_, axes = plt.subplots(1, 2)
axes.reshape(-1)
_.set_tight_layout(1)
plot(runner, axes)
plt.savefig('translate_augmentation_results.png', dpi=150)
plt.show()

print(f"Best validation accuracy with translation augmentation: {runner.best_score:.4f}")