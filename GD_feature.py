import numpy as np
import matplotlib.pyplot as plt

# تثبيت seed للأرقام العشوائية
np.random.seed(42)

# بيانات بسيطة
X = np.random.rand(10) * 10   # 10 نقاط بين 0 و 10
y = 2 * X + 3 + np.random.randn(10)  # خط y = 2x + 3 مع ضوضاء بسيطة

# وزن و بايس ابتدائي
W = 0.0
b = 0.0
learn_rate = 0.01
steps = 20

# دالة خطوة Gradient Descent
def MSEStep_scalar(X, y, W, b, learn_rate):
    n = len(y)
    y_pred = W * X + b
    error = y - y_pred
    W_new = W + (learn_rate / n) * np.dot(X, error)
    b_new = b + (learn_rate / n) * error.sum()
    return W_new, b_new

# تخزين القيم للرسم
W_history = []
b_history = []

# تطبيق Gradient Descent
for step in range(steps):
    W, b = MSEStep_scalar(X, y, W, b, learn_rate)
    W_history.append(W)
    b_history.append(b)
    print(f"Step {step+1}: W={W:.3f}, b={b:.3f}")

# رسم النقاط والخط النهائي
plt.scatter(X, y, color='red', label='Data points')
x_line = np.linspace(X.min(), X.max(), 100)
y_line = W * x_line + b
plt.plot(x_line, y_line, label='Fitted line', color='blue')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Gradient Descent Linear Regression')
plt.legend()
plt.show()
