"""Train a tiny CNN to distinguish synthetic vertical and horizontal lines."""

import torch
from torch import nn


def make_images(samples_per_class=24):
    generator = torch.Generator().manual_seed(12)
    images = torch.rand(samples_per_class * 2, 1, 8, 8, generator=generator) * 0.15
    labels = torch.tensor([0] * samples_per_class + [1] * samples_per_class)
    for index in range(samples_per_class):
        column = 2 + index % 4
        row = 2 + index % 4
        images[index, 0, :, column] += 0.8
        images[samples_per_class + index, 0, row, :] += 0.8
    return images, labels


class SmallCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 8, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(8, 16, kernel_size=3, padding=1),
            nn.ReLU(),
            nn.AdaptiveAvgPool2d(1),
        )
        self.classifier = nn.Linear(16, 2)

    def forward(self, images):
        features = self.features(images).flatten(start_dim=1)
        return self.classifier(features)


def main():
    torch.manual_seed(12)
    images, labels = make_images()
    order = torch.randperm(len(labels))
    train_indices, test_indices = order[:36], order[36:]
    model = SmallCNN()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    loss_function = nn.CrossEntropyLoss()

    for _ in range(35):
        model.train()
        optimizer.zero_grad()
        logits = model(images[train_indices])
        loss = loss_function(logits, labels[train_indices])
        loss.backward()
        optimizer.step()

    model.eval()
    with torch.no_grad():
        predictions = model(images[test_indices]).argmax(dim=1)
        accuracy = (predictions == labels[test_indices]).float().mean().item()
    print("Input tensor shape:", tuple(images.shape))
    print(f"Small synthetic test accuracy: {accuracy:.3f}")
    print("This toy task illustrates convolution shapes, not real-image performance.")


if __name__ == "__main__":
    main()
