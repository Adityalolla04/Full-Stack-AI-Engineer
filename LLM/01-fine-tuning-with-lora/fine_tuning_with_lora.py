import torch
from torch import nn

torch.manual_seed(7)

base = nn.Linear(3, 4, bias=False)
with torch.no_grad():
    base.weight.copy_(torch.eye(4, 3))
base.requires_grad_(False)
base_before = base.weight.detach().clone()

A = nn.Parameter(0.1 * torch.randn(1, 3))
B = nn.Parameter(torch.zeros(4, 1))
optimizer = torch.optim.Adam([A, B], lr=0.05)

def predict(x):
    # Rank = 1 and alpha = 1, so alpha / rank = 1.
    return base(x) + (x @ A.T) @ B.T

x_train = torch.eye(3)
x_test = torch.tensor([[3.0, 2.0, 1.0]])

target_update = torch.tensor([[1.0], [2.0], [0.0], [-1.0]]) @ torch.tensor(
    [[1.0, 0.0, -1.0]]
)
y_train = base(x_train) + x_train @ target_update.T
y_test = torch.tensor([[5.0, 6.0, 1.0, -2.0]])

torch.testing.assert_close(predict(x_test), base(x_test))

for _ in range(200):
    optimizer.zero_grad()
    loss = (predict(x_train) - y_train).square().mean()
    loss.backward()
    optimizer.step()

assert torch.equal(base.weight, base_before)
torch.testing.assert_close(predict(x_test), y_test, atol=0.01, rtol=0)

print("Trainable weights:", A.numel() + B.numel())
print("Test prediction:", predict(x_test).detach().round(decimals=2).tolist())