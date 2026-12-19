"""Train a small GAN to model a two-dimensional Gaussian toy distribution."""

import torch
from torch import nn


def main():
    torch.manual_seed(17)
    generator = nn.Sequential(nn.Linear(2, 16), nn.ReLU(), nn.Linear(16, 2))
    discriminator = nn.Sequential(
        nn.Linear(2, 16), nn.LeakyReLU(0.2), nn.Linear(16, 1)
    )
    generator_optimizer = torch.optim.Adam(generator.parameters(), lr=0.01)
    discriminator_optimizer = torch.optim.Adam(discriminator.parameters(), lr=0.01)
    loss_function = nn.BCEWithLogitsLoss()

    for _ in range(250):
        real = torch.randn(32, 2) + torch.tensor([2.0, -1.0])
        noise = torch.randn(32, 2)
        fake = generator(noise).detach()
        discriminator_optimizer.zero_grad()
        real_loss = loss_function(discriminator(real), torch.ones(32, 1))
        fake_loss = loss_function(discriminator(fake), torch.zeros(32, 1))
        discriminator_loss = real_loss + fake_loss
        discriminator_loss.backward()
        discriminator_optimizer.step()

        generator_optimizer.zero_grad()
        generated = generator(torch.randn(32, 2))
        generator_loss = loss_function(discriminator(generated), torch.ones(32, 1))
        generator_loss.backward()
        generator_optimizer.step()

    with torch.no_grad():
        samples = generator(torch.randn(100, 2))
    print(f"Final discriminator loss: {discriminator_loss.item():.3f}")
    print(f"Final generator loss: {generator_loss.item():.3f}")
    print("Generated sample mean:", samples.mean(dim=0).round(decimals=2).tolist())
    print("A toy GAN run does not establish sample quality or diversity.")


if __name__ == "__main__":
    main()
