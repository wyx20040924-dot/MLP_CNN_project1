# mynn/data_augmentation.py
import numpy as np
from scipy.ndimage import shift, rotate

def augment_translate(images, max_shift=2):
    """
    随机平移图像
    
    Args:
        images: numpy array of shape (batch_size, 784) or (batch_size, 1, 28, 28)
        max_shift: 最大平移像素数
    
    Returns:
        augmented_images: 平移后的图像
    """
    # 判断输入格式
    original_shape = images.shape
    if len(original_shape) == 2 and original_shape[1] == 784:
        # Flattened 格式 [N, 784]
        images = images.reshape(-1, 1, 28, 28)
        reshaped = True
    elif len(original_shape) == 4:
        # 已经是 [N, C, H, W] 格式
        reshaped = False
    else:
        raise ValueError(f"Unsupported image shape: {original_shape}")
    
    batch_size = images.shape[0]
    augmented = np.zeros_like(images)
    
    for i in range(batch_size):
        # 随机生成平移量
        shift_y = np.random.randint(-max_shift, max_shift + 1)
        shift_x = np.random.randint(-max_shift, max_shift + 1)
        
        # 应用平移
        img = images[i, 0]
        shifted = shift(img, (shift_y, shift_x), cval=0, order=0)
        augmented[i, 0] = shifted
    
    # 恢复原始格式
    if reshaped:
        augmented = augmented.reshape(batch_size, -1)
    
    return augmented


def augment_rotate(images, max_angle=10):
    """
    随机旋转图像（默认最大10度）
    
    Args:
        images: numpy array of shape (batch_size, 784) or (batch_size, 1, 28, 28)
        max_angle: 最大旋转角度（度）
    
    Returns:
        augmented_images: 旋转后的图像
    """
    # 判断输入格式
    original_shape = images.shape
    if len(original_shape) == 2 and original_shape[1] == 784:
        images = images.reshape(-1, 1, 28, 28)
        reshaped = True
    elif len(original_shape) == 4:
        reshaped = False
    else:
        raise ValueError(f"Unsupported image shape: {original_shape}")
    
    batch_size = images.shape[0]
    augmented = np.zeros_like(images)
    
    for i in range(batch_size):
        # 随机生成旋转角度
        angle = np.random.uniform(-max_angle, max_angle)
        
        # 应用旋转
        img = images[i, 0]
        rotated = rotate(img, angle, reshape=False, cval=0, order=1)
        augmented[i, 0] = rotated
    
    # 恢复原始格式
    if reshaped:
        augmented = augmented.reshape(batch_size, -1)
    
    return augmented


def augment_combined(images, max_shift=2, max_angle=10):
    """
    组合增强：先旋转后平移
    
    Args:
        images: numpy array of shape (batch_size, 784) or (batch_size, 1, 28, 28)
        max_shift: 最大平移像素数
        max_angle: 最大旋转角度（度）
    
    Returns:
        augmented_images: 增强后的图像
    """
    # 判断输入格式
    original_shape = images.shape
    if len(original_shape) == 2 and original_shape[1] == 784:
        images = images.reshape(-1, 1, 28, 28)
        reshaped = True
    elif len(original_shape) == 4:
        reshaped = False
    else:
        raise ValueError(f"Unsupported image shape: {original_shape}")
    
    batch_size = images.shape[0]
    augmented = np.zeros_like(images)
    
    for i in range(batch_size):
        img = images[i, 0]
        
        # 先旋转
        angle = np.random.uniform(-max_angle, max_angle)
        img = rotate(img, angle, reshape=False, cval=0, order=1)
        
        # 再平移
        shift_y = np.random.randint(-max_shift, max_shift + 1)
        shift_x = np.random.randint(-max_shift, max_shift + 1)
        img = shift(img, (shift_y, shift_x), cval=0, order=0)
        
        augmented[i, 0] = img
    
    # 恢复原始格式
    if reshaped:
        augmented = augmented.reshape(batch_size, -1)
    
    return augmented


def augment_batch(images, labels, augment_type='translate', prob=0.5):
    """
    对 batch 应用数据增强（用于在线增强）
    
    Args:
        images: 图像 batch
        labels: 标签
        augment_type: 增强类型 ('translate', 'rotate', 'combined', None)
        prob: 应用增强的概率
    
    Returns:
        augmented_images, labels
    """
    if augment_type is None or np.random.random() > prob:
        return images, labels
    
    if augment_type == 'translate':
        return augment_translate(images), labels
    elif augment_type == 'rotate':
        return augment_rotate(images), labels
    elif augment_type == 'combined':
        return augment_combined(images), labels
    else:
        raise ValueError(f"Unknown augment_type: {augment_type}")


# 离线增强函数：生成增强后的完整数据集
def create_augmented_dataset(images, labels, augment_type='translate', augment_ratio=1.0):
    """
    创建离线增强的数据集（每个原始样本生成 augment_ratio 个增强样本）
    
    Args:
        images: 原始图像 [N, 784]
        labels: 原始标签 [N]
        augment_type: 增强类型
        augment_ratio: 每个原始样本生成的增强样本数量
    
    Returns:
        augmented_images, augmented_labels
    """
    if augment_type is None:
        return images, labels
    
    # 确定需要生成的增强样本数量
    num_augmented_per_sample = int(augment_ratio)
    if num_augmented_per_sample == 0:
        return images, labels
    
    # 存储增强后的数据
    all_images = []
    all_labels = []
    
    # 添加原始数据
    all_images.append(images)
    all_labels.append(labels)
    
    # 生成增强数据
    for _ in range(num_augmented_per_sample):
        if augment_type == 'translate':
            aug_imgs = augment_translate(images)
        elif augment_type == 'rotate':
            aug_imgs = augment_rotate(images)
        elif augment_type == 'combined':
            aug_imgs = augment_combined(images)
        else:
            raise ValueError(f"Unknown augment_type: {augment_type}")
        
        all_images.append(aug_imgs)
        all_labels.append(labels)
    
    # 合并所有数据
    augmented_images = np.concatenate(all_images, axis=0)
    augmented_labels = np.concatenate(all_labels, axis=0)
    
    # 打乱数据
    shuffle_idx = np.random.permutation(len(augmented_labels))
    augmented_images = augmented_images[shuffle_idx]
    augmented_labels = augmented_labels[shuffle_idx]
    
    return augmented_images, augmented_labels