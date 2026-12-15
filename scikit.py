import numpy as np
from torchvision import datasets
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

print("加载 MNIST（torchvision）...")

# torchvision 下载到 ./data，自动处理镜像与校验
train_ds = datasets.MNIST(root="./data", train=True, download=True)
test_ds = datasets.MNIST(root="./data", train=False, download=True)

# 转成 NumPy：28x28 -> 784，像素归一化到 0~1
X_train = train_ds.data.numpy().reshape(-1, 784) / 255.0
y_train = train_ds.targets.numpy()
X_test = test_ds.data.numpy().reshape(-1, 784) / 255.0
y_test = test_ds.targets.numpy()

print(f"训练集: {X_train.shape}, 测试集: {X_test.shape}")

# 训练逻辑回归
print("训练 LogisticRegression...")
clf = LogisticRegression(max_iter=100, solver="lbfgs", n_jobs=-1)
clf.fit(X_train, y_train)

# 评估
y_pred = clf.predict(X_test)
print("准确率:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred, digits=4))
