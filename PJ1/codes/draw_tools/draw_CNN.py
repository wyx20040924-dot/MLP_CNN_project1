# plot CNN training curves from terminal log
import matplotlib.pyplot as plt

# 自定义颜色（与原始 plot.py 保持一致）
colors_set = {'Kraftime': ('#E3E37D', '#968A62')}
train_color = colors_set['Kraftime'][0]  # '#E3E37D' 浅黄色
dev_color = colors_set['Kraftime'][1]     # '#968A62' 棕色

# 从终端输出中提取的数据
# 训练数据（每100个iteration记录一次）
train_iterations = []
train_losses = []
train_accuracies = []

# 根据你的终端输出填入数据（我已经从你的输出中提取）
train_data = [
    (1, 2.2991, 0.2500), (101, 2.2975, 0.1875), (201, 2.2756, 0.3750),
    (301, 2.2538, 0.3750), (401, 2.1888, 0.2500), (501, 2.0652, 0.5000),
    (601, 1.7752, 0.6250), (701, 1.4156, 0.8125), (801, 0.9313, 0.6875),
    (901, 0.7093, 0.8125), (1001, 1.0151, 0.6250), (1101, 0.6287, 0.8125),
    (1201, 0.5351, 0.8750), (1301, 0.8224, 0.7500), (1401, 0.5527, 0.7500),
    (1501, 0.8033, 0.6875), (1601, 0.3449, 0.9375), (1701, 0.9113, 0.7500),
    (1801, 0.4966, 0.9375), (1901, 0.4591, 0.9375), (2001, 0.4967, 0.8750),
    (2101, 0.4110, 0.8125), (2201, 0.1394, 0.9375), (2301, 0.2768, 0.9375),
    (2401, 0.2202, 0.9375), (2501, 0.8680, 0.8750), (2601, 0.1793, 0.9375),
    (2701, 0.1420, 1.0000), (2801, 0.3490, 0.8750), (2901, 0.2000, 0.9375),
    (3001, 0.2013, 0.9375), (3101, 0.2193, 1.0000), (3126, 0.2006, 0.9375),
    (3226, 0.3724, 0.8125), (3326, 0.1548, 1.0000), (3426, 0.2687, 0.8750),
    (3526, 0.8072, 0.8125), (3626, 0.2554, 0.9375), (3726, 0.1359, 1.0000),
    (3826, 0.1154, 1.0000), (3926, 0.3998, 0.8750), (4026, 0.1707, 0.9375),
    (4126, 0.2515, 0.9375), (4226, 0.0923, 1.0000), (4326, 0.0822, 1.0000),
    (4426, 0.4323, 0.9375), (4526, 0.3405, 0.8750), (4626, 0.5508, 0.8125),
    (4726, 0.4640, 0.7500), (4826, 0.1337, 0.9375), (4926, 0.3297, 0.8750),
    (5026, 0.4182, 0.8750), (5126, 0.3141, 0.8750), (5226, 0.3060, 0.8750),
    (5326, 0.3082, 0.8125), (5426, 0.4606, 0.8750), (5526, 0.7589, 0.8750),
    (5626, 0.2176, 0.9375), (5726, 0.0823, 1.0000), (5826, 0.1740, 1.0000),
    (5926, 0.0509, 1.0000), (6026, 0.4596, 0.8750), (6126, 0.2685, 0.8750),
    (6226, 0.3016, 0.9375), (6251, 0.6454, 0.8750), (6351, 0.4152, 0.8750),
    (6451, 0.2035, 0.9375), (6551, 0.1115, 1.0000), (6651, 0.3215, 0.8750),
    (6751, 0.5581, 0.8125), (6851, 0.5382, 0.8125), (6951, 0.4923, 0.8125),
    (7051, 0.1843, 1.0000), (7151, 0.4653, 0.8750), (7251, 0.4043, 0.9375),
    (7351, 0.8521, 0.8750), (7451, 0.6575, 0.8750), (7551, 0.1939, 0.9375),
    (7651, 0.0599, 1.0000), (7751, 0.1617, 0.9375), (7851, 0.3017, 0.8750),
    (7951, 1.2956, 0.7500), (8051, 0.3168, 0.8750), (8151, 0.1617, 1.0000),
    (8251, 0.2158, 0.9375), (8351, 0.2517, 0.9375), (8451, 0.3216, 0.9375),
    (8551, 0.5830, 0.8125), (8651, 0.3038, 0.7500), (8751, 0.0897, 1.0000),
    (8851, 0.1627, 0.9375), (8951, 0.3918, 0.8750), (9051, 0.3373, 0.8750),
    (9151, 0.2776, 0.8750), (9251, 0.7660, 0.8125), (9351, 0.6494, 0.9375)
]

for iteration, loss, acc in train_data:
    train_iterations.append(iteration)
    train_losses.append(loss)
    train_accuracies.append(acc)

# 验证数据（从终端输出中提取）
dev_data = [
    (401, 0.40500), (901, 0.81620), (1401, 0.85160), (1901, 0.87920),
    (2401, 0.88520), (2901, 0.88780), (3426, 0.89130), (3926, 0.89300),
    (4426, 0.89570), (5426, 0.89910), (6451, 0.89940), (7451, 0.90030),
    (7951, 0.90310)
]

dev_iterations = [d[0] for d in dev_data]
dev_losses = []  # 验证 loss 没有在输出中显示，设为 None
dev_accuracies = [d[1] for d in dev_data]

# 由于验证 loss 没有在输出中，我们需要从 runner 中获取或创建一个近似
# 这里我们创建一个列表，长度与 dev_iterations 相同，但值设为 None
# 这样在绘图时不会显示验证 loss 曲线
dev_losses = [None] * len(dev_iterations)

# 创建图形，与原始 plot.py 风格一致
fig, axes = plt.subplots(1, 2, figsize=(12, 5))
fig.set_tight_layout(True)

# 使用 epochs（iteration 索引）而不是实际 iteration 值，与原始 plot.py 保持一致
epochs = [i for i in range(len(train_iterations))]
dev_epochs = [i for i in range(0, len(train_iterations), len(train_iterations) // len(dev_iterations))][:len(dev_iterations)]

# 绘制训练损失变化曲线
axes[0].plot(epochs, train_losses, color=train_color, label="Train loss")
# 只有当有验证 loss 数据时才绘制
if any(l is not None for l in dev_losses):
    axes[0].plot(dev_epochs, dev_losses, color=dev_color, linestyle="--", label="Dev loss")
axes[0].set_ylabel("loss")
axes[0].set_xlabel("iteration")
axes[0].set_title("")
axes[0].legend(loc='upper right')

# 绘制训练准确率变化曲线
axes[1].plot(epochs, train_accuracies, color=train_color, label="Train accuracy")
# 绘制评价准确率变化曲线
axes[1].plot(dev_epochs, dev_accuracies, color=dev_color, linestyle="--", label="Dev accuracy")
axes[1].set_ylabel("score")
axes[1].set_xlabel("iteration")
axes[1].legend(loc='lower right')

# 打印统计信息
print("=" * 50)
print("CNN Training Results Summary")
print("=" * 50)
print(f"Best validation accuracy: {max(dev_accuracies):.4f}")
print(f"Final training accuracy: {train_accuracies[-1]:.4f}")
print(f"Final training loss: {train_losses[-1]:.4f}")
print("=" * 50)

plt.show()

# 保存图片
fig.savefig('cnn_training_curves.png', dpi=150, bbox_inches='tight')
print("\n图片已保存为 'cnn_training_curves.png'")