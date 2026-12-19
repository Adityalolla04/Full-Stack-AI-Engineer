"""Demonstrate freezing a feature extractor and training a task-specific head."""

import torch
from torch import nn


class FrozenFeatureClassifier(nn.Module):
    def __init__(self):
        super().__init__()
        self.backbone = nn.Sequential(
            nn.Conv2d(1, 6, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d(1),
            nn.Flatten(),
        )
        self.classifier = nn.Linear(6, 2)
        for parameter in self.backbone.parameters():
            parameter.requires_grad = False

    def forward(self, images):
        return self.classifier(self.backbone(images))


def main():
    torch.manual_seed(13)
    images = torch.rand(40, 1, 8, 8)
    labels = torch.tensor([0] * 20 + [1] * 20)
    images[:20, 0, :, 3] += 0.6
    images[20:, 0, 3, :] += 0.6

    model = FrozenFeatureClassifier()
    optimizer = torch.optim.Adam(
        (parameter for parameter in model.parameters() if parameter.requires_grad),
        lr=0.03,
    )
    loss_function = nn.CrossEntropyLoss()
    for _ in range(50):
        optimizer.zero_grad()
        loss = loss_function(model(images), labels)
        loss.backward()
        optimizer.step()

    trainable = sum(
        parameter.numel() for parameter in model.parameters() if parameter.requires_grad
    )
    print(f"Trainable parameters while backbone is frozen: {trainable}")
    print("The backbone here is randomly initialized, not pretrained.")
    print("For real transfer learning, load pretrained weights before freezing it.")


if __name__ == "__main__":
    main()
