import torch
import torch.nn as nn

class Simple3DCNN(nn.Module):
    def __init__(self, num_classes):
        super(Simple3DCNN, self).__init__()

        # Input shape: (Batch, Channels, Frames, Height, Width) -> (B, 3, 16, 112, 112)
        
        self.conv1 = nn.Conv3d(3, 64, kernel_size=3, padding=1)
        self.bn1 = nn.BatchNorm3d(64)
        self.pool1 = nn.MaxPool3d(kernel_size=(1, 2, 2), stride=(1, 2, 2)) # Spatially downsample

        self.conv2 = nn.Conv3d(64, 128, kernel_size=3, padding=1)
        self.bn2 = nn.BatchNorm3d(128)
        self.pool2 = nn.MaxPool3d(kernel_size=(2, 2, 2), stride=(2, 2, 2)) # Spatially and Temporally downsample

        # Adaptive pooling compresses (B, 128, 8, 28, 28) -> (B, 128, 2, 4, 4) for fast CPU inference
        self.avgpool = nn.AdaptiveAvgPool3d((2, 4, 4))
        self.flatten = nn.Flatten()
        self.dropout = nn.Dropout(0.3)

        self.fc1 = nn.Linear(128 * 2 * 4 * 4, 128)
        self.fc2 = nn.Linear(128, num_classes)

        self.relu = nn.ReLU()

    def forward(self, x):
        # Layer 1
        x = self.relu(self.bn1(self.conv1(x)))
        x = self.pool1(x)

        # Layer 2
        x = self.relu(self.bn2(self.conv2(x)))
        x = self.pool2(x)

        x = self.avgpool(x)
        x = self.flatten(x)
        x = self.dropout(x)

        x = self.relu(self.fc1(x))
        x = self.fc2(x)

        return x

if __name__ == "__main__":
    # Test with dummy data (Batch=1, Channels=3, Frames=16, H=112, W=112)
    model = Simple3DCNN(num_classes=10)
    dummy_input = torch.randn(1, 3, 16, 112, 112)
    output = model(dummy_input)
    print(f"Model output shape: {output.shape}") # Should be [1, 10]
